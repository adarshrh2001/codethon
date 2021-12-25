
import dash
from textbx import text_box
from password import password
from navbar import create_navbar
from dash.dependencies import Input, Output, State
import dash_table
import dash_daq as daq
import dash_bootstrap_components as dbc
import dash_core_components as dcc
import dash_html_components as html
import dash_table as dt
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px
import os
import plotly.graph_objects as go
import sqlalchemy
import base64
nav = create_navbar()
username = text_box()
pswd = password()

app = dash.Dash(__name__, suppress_callback_exceptions=True, external_stylesheets=[dbc.themes.LUX])
df = pd.read_csv("Master_Models_Data.csv")
database_username = 'root'
database_password = 'password'
database_ip       = 'localhost'
database_name     = 'leadscore'

database_connection = sqlalchemy.create_engine('mysql+mysqlconnector://{0}:{1}@{2}/{3}'.format(database_username, database_password,database_ip, database_name))
#app.config.suppress_callback_exceptions = True
data=pd.DataFrame()
MasterTable = pd.read_csv('Master_Models_Data.csv')
confusion=pd.read_csv('confusion.csv')
print(confusion)

test_png = 'lift_chart.png'
test_base64 = base64.b64encode(open(test_png, 'rb').read()).decode('ascii')
background_png = 'background.jpg'
background64 = base64.b64encode(open(background_png, 'rb').read()).decode('ascii')
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    html.Div(id='page-content'),
])


index_page = html.Div([
    nav,
    html.Img(src='data:image/png;base64,{}'.format(background64),style={'width':'100%','height':'70%','overflow':'hidden'})
    # dcc.Link('Go to Page 1', href='/page-1'),
    # html.Br(),
    # dcc.Link('Go to Page 2', href='/page-2'),
])

admin_login = html.Div([
        html.Div([
            nav
        ]),
        html.Div([
            html.H3('Enter admin credentials')
        ]),
        html.Div([
            username
        ], style={'margin' : 'auto'}),
        html.Div([
            pswd,
        ]),
        dcc.Link(html.Button("SUBMIT"), href="/admin_dashboard", refresh=True),
    ])


guest_login = html.Div([
        html.Div([
            nav
        ]),
        html.Div([
            html.H3('Enter guest credentials')
        ]),
        html.Div([
            username
        ]),
        html.Div([
            pswd,
        ]),
        dcc.Link(html.Button("SUBMIT"), href="/guest_dashboard", refresh=True),
    ], style={'margin' : 'auto'})

page_1_layout =html.Div(children=[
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
dbc.Container(
    [
        dbc.Row(
            [
                dash_table.DataTable(id="dash_neu", editable=True, row_deletable=True, columns=[{'name': i, 'id': i} for i in df.columns], data=df.to_dict('records')),
                dbc.Col(html.Button('+', id='editing-rows-button', n_clicks=0)),
                dbc.Col(html.Button('update', id='btn-save', n_clicks=0))
            ]
        )]),

            html.Br(),
            html.Div([



            ]),
            # dt.DataTable(
            #     id='tb2',
            #     data =MasterTable.to_dict('records'),
            #     columns=[{"name":i,"id":i,'deletable': True,'renamable': True} for i in MasterTable.columns],
            #     editable=True
            # ),
            # html.Button('Save',id='save-button',n_clicks=0),
            # html.P(id='save-button-hidden',style={'display':'none'})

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


page_2_layout =html.Div(children=[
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
        dcc.Upload(
                id='upload-data',
                children=html.Div([
                    'Drag and Drop or ',
                    html.A('Select Files')
                ]),
                style={
                    'width': '100%',
                    'height': '60px',
                    'lineHeight': '60px',
                    'borderWidth': '1px',
                    'borderStyle': 'dashed',
                    'borderRadius': '5px',
                    'textAlign': 'center',
                    'margin': '10px'
                },
                # Allow multiple files to be uploaded
                multiple=True
            ),
            html.Div(id='output-data-upload'),
            # dt.DataTable(
            #     id='tb2',
            #     data =MasterTable.to_dict('records'),
            #     columns=[{"name":i,"id":i,'deletable': True,'renamable': True} for i in MasterTable.columns],
            #     editable=True
            # ),
            # html.Button('Save',id='save-button',n_clicks=0),
            # html.P(id='save-button-hidden',style={'display':'none'})

    ],style={'display':'block'}
    )
])



@app.callback(
    [dash.dependencies.Output("dash_neu", "data"), dash.dependencies.Output("dash_neu", "columns")],
    [Input("btn-save", "n_clicks"), Input('editing-rows-button', 'n_clicks')],
    [State('dash_neu', 'data'), State('dash_neu', 'columns')]
)
def update(button, clicked, data, columns):
    changed_id = [p['prop_id'] for p in dash.callback_context.triggered][0]
    if 'btn-save' in changed_id:
        df = pd.DataFrame(data)
        df.to_csv('s.csv', encoding='utf-8', index=False)
        os.system("del Master_Models_Data.csv")
        os.system("rename s.csv Master_Models_Data.csv")
        columns = [{'name': i, 'id': i} for i in df.columns]
        data = df.to_dict('records')
        return data, columns
    if 'editing-rows-button' in changed_id:
        if clicked > 0:
             data.append({c['id']: '' for c in columns})
        return data, columns
    return data, columns

# Update the index
@app.callback(dash.dependencies.Output('page-content', 'children'),
              [dash.dependencies.Input('url', 'pathname')])
def display_page(pathname):
    if pathname == '/admin_dashboard':
        return page_1_layout
    elif pathname == '/guest_dashboard':
        return page_2_layout
    elif pathname == "/admin":
        return admin_login
    elif pathname == "/guest":
        return guest_login
    else:
        return index_page
    # You could also return a 404 "URL not found" page here


if __name__ == '__main__':
    app.run_server(debug=True)