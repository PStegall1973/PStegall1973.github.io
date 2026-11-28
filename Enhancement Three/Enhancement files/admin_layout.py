# Administrator Dashboard Layout
# Reuses the original dashboard and adds administrator controls
# Modifies filter label for realignment with buttons

# Page Imports
from dash import html, dcc
from layout import create_layout

# Create Dashboard with Administrative Functions
def create_admin_layout(df):

    # Start with the original dashboard
    dashboard = create_layout(df)

    # Locate the existing dashboard components
    main_content = dashboard.children[1]
    filter_section = main_content.children[2]
    button_row = filter_section.children[1]

    # Align the filter label with the rescue buttons
    # change text color
    filter_section.children[0].style = {
        "textAlign": "left",
        "fontWeight": "bold",
        "marginLeft": "10px",
        "color": "white",
        "marginBottom": "5px"
    }

    # Admin Functions Button Styling
    admin_button_style = {
        'margin': '5px',
        'backgroundColor': '#e0e0e0',
        'color': 'black',
        'border': '2px solid #999',
        'padding': '10px 20px',
        'borderRadius': '8px',
        'cursor': 'pointer',
        'boxShadow': '2px 2px 5px rgba(0, 0, 0, 0.3)',
        'fontWeight': 'bold',
        'transition': 'all 0.2s ease-in-out',
    }

    # Keep the original rescue filter buttons together
    rescue_buttons = html.Div(
        button_row.children,
        style={
            "display": "flex",
            "flexWrap": "wrap",
            "justifyContent": "center"
        }
    )

    # Administrator controls
    admin_buttons = html.Div([
        html.Button(
            "Add Record",
            id="admin-add-record",
            n_clicks=0,
            style=admin_button_style
        ),
        html.Button(
            "Update Record",
            id="admin-update-record",
            n_clicks=0,
            style=admin_button_style
        ),
        html.Button(
            "Delete Record",
            id="admin-delete-record",
            n_clicks=0,
            style=admin_button_style
        )
    ], style={
        "display": "flex",
        "flexWrap": "wrap",
        "justifyContent": "center"
    })

    # Place administrator controls to the right of rescue filters
    button_row.children = [
        rescue_buttons,
        admin_buttons
    ]

    button_row.style = {
        "display": "flex",
        "justifyContent": "space-between",
        "alignItems": "center",
        "flexWrap": "wrap",
        "margin": "10px 0",
        "width": "100%"
    }

######################################
# Layout for Add or Update Record Form
######################################
    add_form = html.Div([
        dcc.Store(id="record-operation", data="add"),
        html.H3("Add Animal Record",  id="add-form-title"),

        html.Div([
            html.Label("Animal ID (required)"),
            dcc.Input(
                id="add-animal-id",
                type="text",
                required=True,
                readOnly=False,
                placeholder="Enter Animal ID"
            ),

            html.Label("Age Upon Outcome"),
            dcc.Input(
                id="add-age-upon-outcome",
                type="text",
                placeholder="Enter Age Upon Outcome"
            ),

            html.Label("Animal Type (required)"),
            dcc.Input(
                id="add-animal-type",
                type="text",
                required=True,
                placeholder="Enter Animal Type"
            ),

            html.Label("Name"),
            dcc.Input(id="add-name", type="text"),

            html.Label("Breed"),
            dcc.Input(id="add-breed", type="text"),

            html.Label("Color"),
            dcc.Input(id="add-color", type="text"),

            html.Label("Date of Birth"),
            dcc.Input(id="add-date-of-birth", type="text"),

            html.Label("Date/Time"),
            dcc.Input(id="add-datetime", type="text"),

            html.Label("Month/Year"),
            dcc.Input(id="add-monthyear", type="text"),

            html.Label("Outcome Subtype"),
            dcc.Input(id="add-outcome-subtype", type="text"),

            html.Label("Outcome Type"),
            dcc.Input(id="add-outcome-type", type="text"),

            html.Label("Sex Upon Outcome"),
            dcc.Input(id="add-sex-upon-outcome", type="text"),

            html.Label("Location Latitude"),
            dcc.Input(id="add-location-lat", type="number"),

            html.Label("Location Longitude"),
            dcc.Input(id="add-location-long", type="number"),

            html.Label("Age Upon Outcome in Weeks"),
            dcc.Input(id="add-age-weeks", type="number"),

            html.Br(),

            html.Button(
                "Save Record",
                id="add-save-record",
                n_clicks=0
            ),

            html.Button(
                "Cancel",
                id="add-cancel-record",
                n_clicks=0
            ),

            html.Div(
                id="add-record-message"
            )
        ])
    ], id="add-record-form",style={"display": "none",
        "width": "25%",
        "margin": "20px auto",
        "padding": "20px",
        "backgroundColor": "white",
        "borderRadius": "8px",
        "boxShadow": "0 2px 8px rgba(0,0,0,0.2)"
    })

    # Insert the hidden Add Record form below the filter buttons
    main_content.children.insert(3, add_form)
    main_content.children.extend([delete_store, delete_confirm])
    return dashboard

# Store the selected animal ID for deletion
delete_store = dcc.Store(id="delete-record-id")

# Confirm before deleting a record
delete_confirm = dcc.ConfirmDialog(
    id="delete-record-confirm",
    message="Are you sure you want to delete this animal record?",
    displayed=False
)