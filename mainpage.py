import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px
import os

app = dash.Dash(__name__)
app.layout = html.Div(children=[
    html.H1(children="NANDI TOYOTA AUTOMOBILES"),
    html.H2(children="Select the Branch "),
    dcc.Dropdown(
        id='demo-dropdown',
        options=[
            {'label': 'Nandi Toyota Utrust Hosur Road-All Purchase', 'value': '1'},
            {'label': 'Popular Bajaj Kochi-Sales', 'value': '2'},
            {'label': 'Popular Hyundai Kochi-New Car Sales', 'value': '3'},
            {'label': 'Nandi Toyota Utrust Hosur Road - Non Trade-in', 'value': '4'},
            {'label': 'Nandi Toyota Utrust Hosur Road - Trade-in', 'value': '5'}
        ],
        value=1,
    ),
    html.Div(id='hide',children=[
        dcc.Graph(id='dd-output-container'),
    ]
    )
])
@app.callback(
    Output('dd-output-container','figure'),
    Input('demo-dropdown', 'value')
)
def update_output(value):
    print(value)
    if value == 'NYC':
        style={'display':'none'}
    else:
        style={'display':'block'}
    os.system('Rscript NandiToyota_LeadScore.R {}'.format(value))
    MasterTable = pd.read_csv('Master_Models_Data.csv')
    temp=MasterTable.loc[int(value)-1,'Prediction File']
    print(temp)
    data = pd.read_csv(temp)
    print(data)
    xsel={
        '1':'Source Type',
        '2':'Enquiry Source',
        '3':'Enquiry Source',
        '4':'Source Name',
        '5':'Source Type'
    }
    barPlot = px.bar(data, x=str(xsel.get(value,'Source Type')), color="Enquiry Status", barmode="group")
    return barPlot

if __name__ == '__main__':
    app.run_server(debug=True)