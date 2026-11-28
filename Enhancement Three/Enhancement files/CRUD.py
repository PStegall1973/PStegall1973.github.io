#!/usr/bin/env Python3
# -*- coding: utf-8 -*-


"""
Created on Wed Mar 19 19:26:23 2025
Modified 11/2026
@author: peterstegall_snhu
"""
# Module Imports
from pymongo import MongoClient
from bson.objectid import ObjectId
import os
from pathlib import Path
from password_security import hash_password


##########################################
# Create AnimalShelter class
# used to interact with MongoDB database
##########################################
class AnimalShelter:

    # Create a user account with a securely hashed password
    def createUser(self, username, password, role):

        if not username or not password:
            raise ValueError("Username and password are required.")

        if role not in ("admin", "user"):
            raise ValueError("Invalid user role.")

        username = username.strip().lower()

        if len(password) < 12:
            raise ValueError("Password must be at least 12 characters.")

        try:
            # Generate the password hash
            password_data = hash_password(password)

            user_data = {
                "username": username,
                "role": role,
                **password_data
            }

            result = self.users.insert_one(user_data)

            return result.acknowledged

        except Exception as e:
            print(f"Error creating user: {e}")
            return False

    # Retrieve a user by username
    def getUser(self, username):

        if not username:
            return None

        try:
            return self.users.find_one(
                {"username": username.strip().lower()}
            )

        except Exception as e:
            print(f"Error retrieving user: {e}")
            return None



    def __init__(self, _username=None, _password=None):

        # Initialize the DB once for each object instantiation
        self.client = None
        self.dataBase = None
        self._init_db()

    def _init_db(self):

        ################################################
        # the MongoDB URI for connecting to Atlas MongoDB
        # Locates the certificate in the certs folder
        #################################################

        uri = os.getenv("MONGO_URI")

        if not uri:
            raise ValueError("MONGO_URI environment variable is not set.")

        BASE_DIR = Path(__file__).resolve().parent
        CERTIFICATE_PATH =BASE_DIR / "certs" / "X509-cert-1159289054927999429.pem"

        # Connect to MongoDB Atlas using X.509 certificate authentication
        self.client = MongoClient(
            uri,
            tls=True,
            tlsCertificateKeyFile=str(CERTIFICATE_PATH)
        )


        # Initialize the database
        self.dataBase = self.client['CS499']

        # Initialize database collections
        self.users = self.dataBase["users"]
        self.animals = self.dataBase["animals"]

        # Enforce unique usernames
        self.users.create_index("username", unique=True)

    # Method to create a record
    def createRecord(self, data):
        if isinstance(data, dict) and data:
            try:
                insertValid = self.dataBase.animals.insert_one(data)
                return insertValid.acknowledged
            except Exception as e:
                print(f"Error inserting record: {e}")
                return False
        else:
            raise ValueError("Invalid data. Must be a non-empty dictionary.")

    # Method to get a document by its ID
    def getRecordById(self, postId):
        try:
            return self.dataBase.animals.find_one({'_id': ObjectId(postId)})
        except Exception as e:
            print(f"Error retrieving record by ID: {e}")
            return None

    # Get records with criteria
    def getRecordCriteria(self, criteria=None):
        try:
            query = criteria if isinstance(criteria, dict) else {}
            return list(self.dataBase.animals.find(query, {'_id': 0}))  # Convert cursor to list
        except Exception as e:
            print(f"Error retrieving records: {e}")
            return []

    # Method to update a record based on given criteria
    def updateRecord(self, find_criteria, update_data):
        if isinstance(find_criteria, dict) and isinstance(update_data, dict):
            try:
                result = self.dataBase.animals.update_many(find_criteria, {'$set': update_data})

                # Returns the number of documents modified
                return result.modified_count
            except Exception as e:
                print(f"Error updating record: {e}")
                return 0
        else:
            raise ValueError("Both arguments must be dictionaries.")

    # Method to delete a record based on given criteria
    def deleteRecord(self, find_criteria):
        if isinstance(find_criteria, dict):
            try:
                result = self.dataBase.animals.delete_many(find_criteria)
                return result.deleted_count  # Returns the number of documents deleted
            except Exception as e:
                print(f"Error deleting record: {e}")
                return 0
        else:
            raise ValueError("Criteria must be a dictionary.")
