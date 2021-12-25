import dash_core_components as dcc
import dash_html_components as html
from dash.dependencies import Input, Output
from home import create_page_home
from admin import admin_login
from admin_dashboard import admin_dashboard
from guest_dashboard import guest_dashboard
from guest import guest_login
from app import app
import pandas as pd
import plotly.express as px
import os
import base64
server = app.server
# app.config.suppress_callback_exceptions = True

app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    html.Div(id='page-content')
])


@app.callback(Output('page-content', 'children'),
              [Input('url', 'pathname')])
def display_page(pathname):
    if pathname == '/admin':
        return admin_login()
    if pathname == '/guest':
        return guest_login()
    if pathname == "/admin_dashboard":
        return admin_dashboard()
    if pathname == "/guest_dashboard":
        return guest_dashboard()
    else:
        return create_page_home()


    @app.callback(
        Output('hide', 'style'),
        Output('dd-output-container', 'figure'),
        Output('pie-plot', 'figure'),
        Input('demo-dropdown', 'value'),
    )
    def update_output(value):
        global MasterTable
        global data
        global barPlot
        global piePlot
        global test_png
        global test_base64
        if value == 'NYC':
            style = {'display': 'none'}
        else:
            style = {'display': 'block'}
        os.system('Rscript NandiToyota_LeadScore.R {}'.format(value))
        test_png = 'lift_chart' + str(value) + '.png'
        test_base64 = base64.b64encode(open(test_png, 'rb').read()).decode('ascii')
        temp = MasterTable.loc[int(value) - 1, 'Prediction File']
        data = pd.read_csv(temp)
        xsel = {
            '1': 'Source Type',
            '2': 'Enquiry Source',
            '3': 'Enquiry Source',
            '4': 'Source Name',
            '5': 'Source Type'
        }
        data['ProbInPercentage'] = data['Predicted Prob.1'] * 100
        data['ProbInPercentage'] = data['ProbInPercentage'].astype(int)
        # print(data['ProbInPercentage'])
        # data.to_sql(con=database_connection, name=temp[:-4], if_exists='replace')
        barPlot = px.histogram(data, x=str(xsel.get(value, 'Source Type')), color="Enquiry Status", barmode="group")
        piePlot = px.pie(data, names='ProbInPercentage', values='ProbInPercentage', hole=.4,
                         title="Percentage of Enquiries of Prediction Probablity")
        return style, barPlot, piePlot

    # @app.callback(
    #     Output('save-button-hidden', 'children'),
    #     Input('save-button', 'n-clicks')
    # )
    # def update_master_table(btn1):
    #     changed_id = [p['prop_id'] for p in callback_context.triggered][0]
    #     if 'save-button' in changed_id:
    #         print(MasterTable)

if __name__ == '__main__':
    app.run_server(debug=False)
