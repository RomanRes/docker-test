from dash import Dash, html

# Initialize the Dash app
app = Dash(__name__)

# Define the layout of the app
app.layout = html.Div([
    html.H1("Hello from Dash & Docker!"),
    html.P("This is a very simple Dash application."),
    html.Div("Docker makes deployment easy and consistent.")
])

if __name__ == '__main__':
    # 'run_server' is obsolete in newer Dash versions, use 'run' instead.
    # host='0.0.0.0' is required to make the app accessible from outside the container.
    app.run(debug=True, host='0.0.0.0', port=8050)