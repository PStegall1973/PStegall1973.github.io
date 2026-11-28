##################################
# This Page Contains the Layout
# Information for the Login Page
################################

# Page imports
from dash import html, dcc, Input, Output, State
from password_security import verify_password
from layout import create_layout
from admin_layout import create_admin_layout
from dash.exceptions import PreventUpdate

# Create Login page layout
def create_login_layout(app, message=""):

    #Get image from assets folder
    earth_url = app.get_asset_url("earth.gif") # AI generated rotating earth GIF
    logo_url = app.get_asset_url("my-image.png") # Original assignment provided image

    # Login page contents
    return html.Div(


        [
            # Grazioso Salvare image
            html.Div(
                html.Img(
                    src=logo_url,
                    style={
                        "width": "400px",
                        "maxWidth": "80%",
                        "height": "auto"
                    }
                ),
                style={
                    "position": "absolute",
                    "top": "35%",
                    "left": "50%",
                    "transform": "translate(-50%, -50%)",
                    "textAlign": "center",
                    "width": "100%"
                }
            ),
            #################################
            # Login fields
            ################################

            # Username Field
            html.Div(
                [
                    html.Label("Username",
                               style={
                                   "color": "white",
                                   "fontWeight": "bold",
                               }
                    ),

                    dcc.Input(
                        id="login-username",
                        type="text",
                        placeholder="Enter Username",
                        style={
                            "width": "280px",
                            "padding": "10px",
                            "borderRadius": "5px",
                            "border": "1px solid #ccc",
                        }
                    ),

                    html.Br(),
                    html.Br(),
                    
                    # Password Field
                    html.Label("Password",
                               style={
                                   "color": "white",
                                   "fontWeight": "bold"
                               }
                    ),
                    dcc.Input(
                        id="login-password",
                        type="password",
                        placeholder="Enter Password",
                        style={
                            "width": "280px",
                            "padding": "10px",
                            "borderRadius": "5px",
                            "border": "1px solid #ccc",
                            "marginBottom": "10px",
                        }
                    ),

                    html.Br(),
                    html.Br(),

                    # Login Button
                    html.Button("Login",
                                id="login-button",
                                n_clicks=0,
                                style={
                                    "width": "305px",
                                    "padding": "10px",
                                    "backgroundColor": "#286090",
                                    "color": "white",
                                    "fontWeight": "bold",
                                    "borderRadius": "5px",
                                    "border": "none",
                                    "cursor": "pointer",
                                }
                    ),

                    html.Div(
                        message,
                        id="login-message",
                        style={
                            "color": "red",
                            "marginTop": "10px",
                            "fontWeight": "bold",
                        }
                    )
                ],
                style={
                    "position": "absolute",
                    "bottom": "40px",
                    "left": "50%",
                    "transform": "translatex(-50%)",
                    "display": "flex",
                    "flexDirection": "column",
                    "alignItems": "center",
                    "width": "100%",
                }
            )

        ],

        # Background image settings
        style={
            "backgroundImage": f"url({earth_url})",
            "backgroundSize": "cover",
            "backgroundPosition": "center center",
            "backgroundRepeat": "no-repeat",
            "width": "100%",
            "height": "100vh",
            "position": "relative",
            "overflow": "hidden"
        }
    )

# Login callback
def register_login_callback(app, shelter, df):

    @app.callback(
        Output("page-content", "children"),
        Input("login-button", "n_clicks"),
        Input("login-username", "n_submit"),
        Input("login-password", "n_submit"),
        State("login-username", "value"),
        State("login-password", "value"),
        prevent_initial_call=True
    )
###########################################
# Function to Handle User Login
##########################################

    def handle_login(_button_clicks, _username_enter, _password_enter,
                     username, password):

        if not username or not password:
            return create_login_layout(
                app,
                "Please enter both username and password."
            )

        # Retrieve the account from MongoDB
        account = shelter.getUser(username)

        # Verify the submitted password
        if account and verify_password(password, account):
            role = account.get("role")

            if role == "admin":
                return create_admin_layout(df)

            elif role == "user":
                return create_layout(df)

        return create_login_layout(
            app,
            "Invalid username or password."
        )

##################################
# Log out of Dashboard
# and return to login page
##################################
def register_logout_callback(app):

    @app.callback(
        Output("page-content", "children", allow_duplicate=True),
        Input("logout-button", "n_clicks"),
        prevent_initial_call=True
    )
    def handle_logout(n_clicks):
        if not n_clicks:
            raise PreventUpdate

        return create_login_layout(app)