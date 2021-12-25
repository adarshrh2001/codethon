import dash
from dash import dcc,callback_context
from dash import html
import dash_table as dt
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px
import os
import numpy as np
import plotly.graph_objects as go
import sqlalchemy
import base64
from PIL import Image

database_username = 'root'
database_password = 'password'
database_ip       = 'localhost'
database_name     = 'leadscore'

database_connection = sqlalchemy.create_engine('mysql+mysqlconnector://{0}:{1}@{2}/{3}'.format(database_username, database_password,database_ip, database_name))
app = dash.Dash(__name__)
data=pd.DataFrame()
MasterTable = pd.read_csv('Master_Models_Data.csv')
confusion=pd.read_csv('confusion.csv')
print(confusion)
# fig = go.Figure(data=[go.Table(
#     header=dict(values=['','0', '1'],
#                 line_color='darkslategray',
#                 fill_color='lightcyan',
#                 align='left'),
#
#     cells=dict(values=[confusion.loc(0), # 1st column
#                        confusion.loc(1),
#                       ], # 2nd column
#                line_color='darkslategray',
#                fill_color='lightcyan',
#                align='left'))
# ])
# fig.update_layout(width=500, height=300)
test_png = 'lift_chart.png'
test_base64 = base64.b64encode(open(test_png, 'rb').read()).decode('ascii')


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
        dcc.Graph(
            id='dd-output-container',
        ),

        html.Div(children=[
            dcc.Graph(
                id='pie-plot',
            ),
        ]),



        html.Div(children=[
            # fig.show(),
            html.Img(src='data:image/png;base64,{}'.format(test_base64),style={'height':'35%','width':'35%'}),
            dt.DataTable(
                    style_data={
                        'height':'auto',
                        'width':'10px'
                    },
                    id='tb1',
                    data=confusion.to_dict('records'),
                    columns=[{"name":i,"id":i} for i in confusion.columns],
                )
                ]),
            html.Br(),
            html.Br(),
            html.Br(),
            html.Br(),
            dt.DataTable(
                id='tb2',
                data =MasterTable.to_dict('records'),
                columns=[{"name":i,"id":i,'deletable': True,'renamable': True} for i in MasterTable.columns],
                editable=True
            ),
            html.Button('Save',id='save-button',n_clicks=0),
            html.P(id='save-button-hidden',style={'display':'none'})

    ],style={'display':'block'}
    )
])
@app.callback(
    Output('hide','style'),
    Output('dd-output-container','figure'),
    Output('pie-plot','figure'),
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
        style={'display':'none'}
    else:
        style={'display':'block'}
    os.system('Rscript NandiToyota_LeadScore.R {}'.format(value))
    test_png = 'lift_chart'+str(value)+'.png'
    test_base64 = base64.b64encode(open(test_png, 'rb').read()).decode('ascii')
    temp=MasterTable.loc[int(value)-1,'Prediction File']
    data = pd.read_csv(temp)
    xsel={
        '1':'Source Type',
        '2':'Enquiry Source',
        '3':'Enquiry Source',
        '4':'Source Name',
        '5':'Source Type'
    }
    data['ProbInPercentage']=data['Predicted Prob.1']*100
    data['ProbInPercentage']=data['ProbInPercentage'].astype(int)
    #print(data['ProbInPercentage'])
    #data.to_sql(con=database_connection, name=temp[:-4], if_exists='replace')
    barPlot = px.histogram(data, x=str(xsel.get(value,'Source Type')), color="Enquiry Status", barmode="group")
    piePlot = px.pie(data,names='ProbInPercentage',values='ProbInPercentage', hole=.4,title="Percentage of Enquiries of Prediction Probablity")
    return style,barPlot,piePlot

@app.callback(
    Output('save-button-hidden','children'),
    Input('save-button','n-clicks')
)
def update_master_table(btn1):
    changed_id = [p['prop_id'] for p in callback_context.triggered][0]
    if 'save-button' in changed_id:
        print(MasterTable)

# if __name__ == '__main__':
#     app.run_server(debug=True)