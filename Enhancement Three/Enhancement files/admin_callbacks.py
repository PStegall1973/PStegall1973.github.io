###########################################################
# This page contains the callbacks for the admin dashboard
##########################################################

# Page Imports
from dash import Input, Output, State, callback_context, no_update

# Admin Dashboard Callback Function
def register_admin_callbacks(app, shelter):

    @app.callback(
        Output("add-record-form", "style"),
        Output("add-record-message", "children"),
        Output("datatable-id", "data"),
        Output("add-form-title", "children"),
        Output("record-operation", "data"),
        Output("add-animal-id", "value"),
        Output("add-age-upon-outcome", "value"),
        Output("add-animal-type", "value"),
        Output("add-name", "value"),
        Output("add-breed", "value"),
        Output("add-color", "value"),
        Output("add-date-of-birth", "value"),
        Output("add-datetime", "value"),
        Output("add-monthyear", "value"),
        Output("add-outcome-subtype", "value"),
        Output("add-outcome-type", "value"),
        Output("add-sex-upon-outcome", "value"),
        Output("add-location-lat", "value"),
        Output("add-location-long", "value"),
        Output("add-age-weeks", "value"),

        Input("admin-add-record", "n_clicks"),
        Input("admin-update-record", "n_clicks"),
        Input("add-save-record", "n_clicks"),
        Input("add-cancel-record", "n_clicks"),

        State("add-animal-id", "value"),
        State("add-age-upon-outcome", "value"),
        State("add-animal-type", "value"),
        State("add-name", "value"),
        State("add-breed", "value"),
        State("add-color", "value"),
        State("add-date-of-birth", "value"),
        State("add-datetime", "value"),
        State("add-monthyear", "value"),
        State("add-outcome-subtype", "value"),
        State("add-outcome-type", "value"),
        State("add-sex-upon-outcome", "value"),
        State("add-location-lat", "value"),
        State("add-location-long", "value"),
        State("add-age-weeks", "value"),
        State("record-operation", "data"),
        State("datatable-id", "data"),
        State("datatable-id", "selected_rows"),

        prevent_initial_call=True
    )
    def handle_admin_record(
        _add_clicks,
        _update_clicks,
        _save_clicks,
        _cancel_clicks,
        animal_id,
        age_upon_outcome,
        animal_type,
        name,
        breed,
        color,
        date_of_birth,
        datetime,
        monthyear,
        outcome_subtype,
        outcome_type,
        sex_upon_outcome,
        location_lat,
        location_long,
        age_weeks,
        operation,
        table_data,
        selected_rows
    ):

        clicked_id = callback_context.triggered_id

        visible_style = {
            "display": "block",
            "width": "25%",
            "margin": "20px auto",
            "padding": "20px",
            "backgroundColor": "white",
            "borderRadius": "8px",
            "boxShadow": "0 2px 8px rgba(0,0,0,0.2)"
        }

        hidden_style = {"display": "none"}

        # Open a blank form for adding a record
        if clicked_id == "admin-add-record":

            return (
                visible_style, "", no_update,
                "Add Animal Record", "add",
                *([None] * 15)
            )

        # Open the form with the selected animal's information
        # Update Record

        if clicked_id == "admin-update-record":

            if not selected_rows or not table_data:
                return (
                    visible_style,
                    "Please select an animal from the table first.",
                    no_update,
                    no_update,
                    no_update,
                    *([no_update] * 15)
                )

            row_index = selected_rows[0]

            if row_index >= len(table_data):
                return (
                    hidden_style,
                    "Unable to locate the selected animal.",
                    no_update,
                    no_update,
                    no_update,
                    *([no_update] * 15)
                )

            record = table_data[row_index]


            # Update Animal Record
            return (
                visible_style, "",
                no_update,
                "Update Animal Record",
                "update",
                record.get("animal_id"),
                record.get("age_upon_outcome"),
                record.get("animal_type"),
                record.get("name"),
                record.get("breed"),
                record.get("color"),
                record.get("date_of_birth"),
                record.get("datetime"),
                record.get("monthyear"),
                record.get("outcome_subtype"),
                record.get("outcome_type"),
                record.get("sex_upon_outcome"),
                record.get("location_lat"),
                record.get("location_long"),
                record.get("age_upon_outcome_in_weeks"),
            )

        # Close the form
        if clicked_id == "add-cancel-record":

            return (
                hidden_style, "",
                no_update,
                no_update,
                no_update,
                *([no_update] * 15)
            )

        # Save the record
        if clicked_id == "add-save-record":

            if not animal_id or not animal_id.strip():
                return (
                    visible_style, "Animal ID is required.",
                    no_update,
                    no_update,
                    no_update,
                    *([no_update] * 15)
                )

            if not animal_type or not animal_type.strip():
                return (
                    visible_style, "Animal Type is required.",
                    no_update,
                    no_update,
                    no_update,
                    *([no_update] * 15)
                )

            # Prepare the animal data
            data = {
                "animal_id": animal_id.strip(),
                "age_upon_outcome": age_upon_outcome or None,
                "animal_type": animal_type.strip(),
                "name": name or None,
                "breed": breed or None,
                "color": color or None,
                "date_of_birth": date_of_birth or None,
                "datetime": datetime or None,
                "monthyear": monthyear or None,
                "outcome_subtype": outcome_subtype or None,
                "outcome_type": outcome_type or None,
                "sex_upon_outcome": sex_upon_outcome or None,
                "location_lat": location_lat,
                "location_long": location_long,
                "age_upon_outcome_in_weeks": age_weeks,
            }

            # Add a new record
            if operation == "add":

                success = shelter.createRecord(data)

            # Update an existing record
            elif operation == "update":

                update_data = {
                    key: value
                    for key, value in data.items()
                    if key != "animal_id"
                }

                success = shelter.updateRecord(
                    {"animal_id": animal_id},
                    update_data
                ) > 0

            else:
                return (
                    visible_style, "Invalid record operation.",
                    no_update,
                    no_update,
                    no_update,
                    *([no_update] * 15)
                )

            if success:

                records = shelter.getRecordCriteria({})

                return (
                    hidden_style, "Record successfully saved.",
                    records,
                    no_update,
                    no_update,
                    *([no_update] * 15)
                )

            return (
                visible_style,
                "Unable to save changes. No record was modified or the operation failed.",
                no_update,
                no_update,
                no_update,
                *([no_update] * 15)
            )

        return (
            no_update,
            no_update,
            no_update,
            no_update,
            no_update,
            *([no_update] * 15)
        )
    
    # Delete Record Callback
    @app.callback(
        Output("datatable-id", "data"),
        Output("delete-record-confirm", "displayed"),
        Output("delete-record-confirm", "message"),
        Output("delete-record-id", "data"),

        Input("admin-delete-record", "n_clicks"),
        Input("delete-record-confirm", "submit_n_clicks"),

        State("datatable-id", "data"),
        State("datatable-id", "selected_rows"),
        State("delete-record-id", "data"),

        prevent_initial_call=True
    )

    # Function for Deleting an Animal Record
    def handle_delete_record(
        _delete_clicks,
        _confirm_clicks,
        table_data,
        selected_rows,
        animal_id
    ):

        clicked_id = callback_context.triggered_id

        # User clicks Delete Record
        if clicked_id == "admin-delete-record":

            if not selected_rows:
                return (
                    no_update,
                    True,
                    "Please select an animal record first.",
                    None
                )

            row_index = selected_rows[0]

            if row_index >= len(table_data):
                return (
                    no_update,
                    True,
                    "Unable to locate the selected animal.",
                    None
                )

            record = table_data[row_index]
            animal_id = record.get("animal_id")

            if not animal_id:
                return (
                    no_update,
                    True,
                    "The selected record does not have an Animal ID.",
                    None
                )

            return (
                no_update,
                True,
                f"Are you sure you want to delete Animal ID {animal_id}?",
                animal_id
            )

        # User confirms deletion
        if clicked_id == "delete-record-confirm":

            if not animal_id:
                return no_update, False, no_update, None

            deleted = shelter.deleteRecord(
                {"animal_id": animal_id}
            )

            if deleted > 0:
                records = shelter.getRecordCriteria({})
                return records, False, no_update, None

            return (
                no_update,
                False,
                no_update,
                None
            )

        return no_update, no_update, no_update, no_update
