# Main Application entry point
# For the Animal Shelter Dashboard
# Connects the Database, Layout, Login, and Callback Modules

# Page Imports
from dash import Dash, html
from CRUD import AnimalShelter
from dashboard_callbacks import register_callbacks
import pandas as pd
from login import create_login_layout, register_login_callback, register_logout_callback
import logging
from admin_callbacks import register_admin_callbacks

# Error loging
logging.getLogger("werkzeug").setLevel(logging.ERROR)

shelter = AnimalShelter()

# Load initial DB records
df = pd.DataFrame.from_records(
    shelter.getRecordCriteria({})
)

# Create Dash application
app = Dash(__name__,
    suppress_callback_exceptions=True)

# Create dashboard layout
app.layout = html.Div(
    id="page-content",
    children=create_login_layout(app)
)


# Register dashboard callbacks
register_callbacks(app, shelter)
register_admin_callbacks(app, shelter)
register_login_callback(app, shelter, df)
register_logout_callback(app)

# Start application
if __name__ == "__main__":
   app.run(debug=False,use_reloader=False)