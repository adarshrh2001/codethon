import datetime
import dash
import io
from textbx import text_box
from password import password
from navbar import create_navbar
from signout import create_signout
from dash.dependencies import State
import dash_table
import dash_bootstrap_components as dbc
import dash_core_components as dcc
import dash_html_components as html
import dash_table as dt
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px
import os
import sqlalchemy
import base64


nav = create_navbar()
signout = create_signout()
username = text_box()
pswd = password()
data=pd.DataFrame()
app = dash.Dash(__name__, suppress_callback_exceptions=True, external_stylesheets=[dbc.themes.LUX])

database_username = 'root'
database_password = 'password'
database_ip       = 'localhost'
database_name     = 'leadscore'
UPLOAD_DIRECTORY = "C:/Users/srika/Documents/Codeathon7to7/Frontend"
database_connection = sqlalchemy.create_engine('mysql+mysqlconnector://{0}:{1}@{2}/{3}'.format(database_username, database_password,database_ip, database_name))


df = pd.read_csv("Master_Models_Data.csv")
MasterTable = pd.read_csv('Master_Models_Data.csv')
confusion = pd.read_csv('confusion.csv')
# print("*****************************************************")
# print(confusion)

confusion.iloc[1, 0] = "PREDICTED NEGATIVE"
confusion.iloc[0, 0] = "PREDICTED POSITIVE"
confusion.rename(columns = {'Unnamed: 0' : '', '1' : 'Actually Positive', '0' : 'Actually Negative'}, inplace = True)


test_png = 'lift_chart.png'
test_base64 = base64.b64encode(open(test_png, 'rb').read()).decode('ascii')

background_png = 'background.jpg'
background64 = base64.b64encode(open(background_png, 'rb').read()).decode('ascii')

background2_png = 'background2.jpg'
background64_2 = base64.b64encode(open(background2_png, 'rb').read()).decode('ascii')

app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    html.Div(id='page-content'),
])

index_page = html.Div([
    nav,
    html.Img(src='data:image/png;base64,{}'.format(background64),style={'width':'62%','height':'30%','overflow':'hidden'}),
    html.Img(src='data:image/png;base64,{}'.format(background64_2),style={'width':'28%','height':'30%','overflow':'hidden'}),
])

admin_login = html.Div(children=[
        html.Div([
            nav
        ]),
        html.Div([
            html.Div(id='Login',children=[
                html.Div([
                    html.H3('Enter admin credentials')
                ]),
                html.Div([
                    username
                ], style={'margin' : 'auto','padding':'1em 8em'}),
                html.Div([
                    pswd,
                ], style={'margin' : 'auto','padding':'1em 8em'}),
                dcc.Link(html.Button("SUBMIT"), href="/admin_dashboard", refresh=True, style={'margin' : 'auto','padding':'2em 12em'}),
            ],style={'position':'absolute','left':'40%','top':'35%'})
        ],style={'background-image':"url('background.jpg')"})
    ])


guest_login = html.Div(id='Login',children=[
        html.Div([
            nav
        ]),
        html.Div([
            html.Div(id='Login',children=[
                html.Div([
                    html.H3('Enter guest credentials')
                ]),
                html.Div([
                    username
                ], style={'margin' : 'auto','padding':'1em 8em'}),
                html.Div([
                    pswd,
                ], style={'margin' : 'auto','padding':'1em 8em'}),
                dcc.Link(html.Button("SUBMIT"), href="/guest_dashboard", refresh=True, style={'margin' : 'auto','padding':'2em 12em'}),
            ],style={'position':'absolute','left':'40%','top':'35%'})
        ],style={'background-image':"url('background.jpg')"})
    ], style={'margin' : 'auto'})


bivar_layout = html.Div(
    [
        html.Div([
            dcc.Dropdown(
                id='x_data',
                options=[{'label': x, 'value': x} for x in data.columns],
            ),
        ], style={'width': '20%', 'display': 'inline-block'}),
        html.Div([
            dcc.Dropdown(
                id='y_data',
                options=[{'label': x, 'value': x} for x in data.columns],
            ),
        ], style={'width': '20%', 'display': 'inline-block'}
        ),

        html.Hr(),
        dcc.Graph(
            id='plot'
        )
    ]
)

y_layout = html.Div([
    dcc.Dropdown(
        id='y-dropdown',
        options=[{'label':x, 'value':x} for x in data.columns[1:]],
        value='NYC'
    ),
    html.Div(id='y-output-container')
])

@app.callback(
    Output('x-output-container', 'children'),
    Input('x-dropdown', 'value')
)

def update_output_x(value):
    return 'You have selected "{}"'.format(value)



@app.callback(
    Output('y-output-container', 'children'),
    Input('y-dropdown', 'value')
)

def update_output_y(value):
    return 'You have selected "{}"'.format(value)

page_1_layout = html.Div(children=[
    html.Div([
        signout
    ]),
    html.Br(),
    html.Br(),
    html.Br(),
    html.Div([
        html.H1(children="NANDI TOYOTA AUTOMOBILES",style={'font-size':'50px'}),
        html.Br(),
        html.Br(),
        html.H2(children="Select the Branch ",style={'position':'relative','left':'13%'}),
    ],style={'position':'relative','margin':'0px','left':'25%','top':'10%'}),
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
        style={'background':'#d5f5dd'}
    ),
    html.Div(id='hide',children=[
        html.Div(children=[
            html.Br(),
            html.Br(),
            html.H3('Percentage of Enquires of Prediction Probability',style={'position':'relative','margin':'0px','left':'25%','top':'10%' }),
            dcc.Graph(
                id='pie-plot',
            ),
        ]),
       bivar_layout,
        html.Div(children=[
            html.Br(),
            html.Br(),
            html.Br(),

            dcc.Graph(
                id='dd-output-container',
            ),
        ]),
        html.Div(children=[
            html.Br(),
            html.Br(),
            html.H3('Car Models prefered by Users',style={'position':'relative','margin':'0px','left':'25%','top':'10%' }),
            dcc.Graph(
                id='pie-plot2',
            ),
        ]),
        html.Div(children=[
            html.Br(),
            html.Br(),
            html.Br(),
            html.Div([
                html.Div([
                    html.H3('Lift Chart', style={'position': 'relative', 'left': '13%'}),
                    html.Br(),
                    html.Img(src='data:image/png;base64,{}'.format(test_base64),style={'height':'35%','width':'35%'}),
                ], style={'display' : 'inline', 'padding-left' : '100px'}),
                #html.Img(src='data:image/png;base64,{}'.format(test_base64),style={'height':'35%','width':'35%'}),

                html.Div([
                    html.H3('Confusion Matrix', style={'position': 'relative', 'left': '32%'}),
                    html.Br(),
                    dt.DataTable(
                        style_data={
                            'height' : '180px',
                            'width': '180px',
                            'maxWidth': '180px',
                            'minWidth': '180px',
                            'textAlign' : 'center'
                        },
                        fill_width=False,
                        # id='tb1',
                        data = confusion.to_dict('records'),
                        columns=[{"name": i, "id": i} for i in confusion.columns],
                        # style_data={
                        #     'height':'200px',
                        #     'width': '1px'
                        # }
                    )
                ], style={'display': 'inline', 'float' : 'right', 'position': 'relative', 'right': '10%', 'top' : '20%'}),


            ]
            ),
            ], style={'float' : 'left', 'padding' : '25px 50px 75px'}),
            html.Br(),
            html.Br(),
            html.Br(),
            html.Br(),


     html.Br(),
                html.Br(),
                html.Br(),
        html.Br(),
        #html.Hr(),


                html.Br(),
                html.Div([
                    html.Br(),
                    html.Br(),
                    html.H3("Edit the Master Table here ", style={'padding' : '25px 50px 75px'}),
                    dbc.Container(
                        [
                            dbc.Row(
                                [
                                    dash_table.DataTable(id="dash_neu", editable=True, row_deletable=True,
                                                         columns=[{'name': i, 'id': i} for i in df.columns],
                                                         data=df.to_dict('records'),

                                                         style_cell_conditional=[
                                                             {'if': {'column_id': 'MODELID'},
                                                              'width': '10%'},

                                                         ]
                                                         ,

                                                         style_cell={
        'height': 'auto',
        # all three widths are needed
        'minWidth': '180px', 'width': '180px', 'maxWidth': '180px',
        'whiteSpace': 'normal'
    },


                                                         ),



                                    dbc.Col(html.Button('+', id='editing-rows-button', n_clicks=0)),
                                    html.Br(),
                                    html.Br(),
                                    dbc.Col(html.Button('update', id='btn-save', n_clicks=0))
                                ]
                            )],  style={'padding' : '25px 50px 75px'}),

                ], style={'position' : 'relative', 'top' : '20%'}),

            html.H3("Upload files here ", style={'padding' : '25px 50px 75px'}),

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
                html.Br(),
                html.Br(),
                html.Div(id='output-data-upload'),
    ],style={'display':'block'}
    )
])


@app.callback(
    Output('hide','style'),
    Output('dd-output-container','figure'),
    Output('pie-plot','figure'),
    Output('pie-plot2','figure'),
    Input('demo-dropdown', 'value'),
)

def update_output(value):
    global MasterTable
    global data
    global barPlot
    global piePlot
    global piePlot2
    global test_png
    global test_base64
    if value == 'NYC':
        style={'display':'none'}
    else:
        style={'display':'block'}
    os.system('Rscript NandiToyota_LeadScore.R {}'.format(value))
    test_png = 'lift_chart'+str(value)+'.png'
    print(test_png)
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
    xsel2 = {
        '1': 'Model',
        '2': 'Enquiry Model',
        '3': 'Enq_Model',
        '4': 'Model',
        '5': 'Model'
    }
    data['ProbInPercentage']=data['Predicted Prob.1']*100
    data['ProbInPercentage']=data['ProbInPercentage'].astype(int)

    #data.to_sql(con=database_connection, name=temp[:-4], if_exists='replace')
    barPlot = px.histogram(data, x=str(xsel.get(value,'Source Type')), color="Enquiry Status", barmode="group")
    piePlot = px.pie(data,names='ProbInPercentage',values='ProbInPercentage', hole=.4)
    print(data[str(xsel2.get(value,'Model'))])
    piePlot2 = px.histogram(data,x=str(xsel2.get(value,'Model')))
    return style,barPlot,piePlot,piePlot2

@app.callback(
    dash.dependencies.Output('plot', 'figure'),
    [dash.dependencies.Input('x_data', 'value'),dash.dependencies.Input('y_data', 'value')]
)
def update_date_dropdown(value1,value2):
    global data
    barPlot = px.histogram(data,x=value1,color=value2,barmode="group")
    return barPlot

page_2_layout = html.Div(children=[
    html.Div([
        signout
    ]),
    html.Br(),
    html.Br(),
    html.Br(),
    html.Div([
        html.H1(children="NANDI TOYOTA AUTOMOBILES",style={'font-size':'50px'}),
        html.Br(),
        html.Br(),
        html.H2(children="Select the Branch ",style={'position':'relative','left':'13%'}),
    ],style={'position':'relative','margin':'0px','left':'25%','top':'10%'}),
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
        style={'background':'#d5f5dd'}
    ),
    html.Div(id='hide',children=[
        html.Div(children=[
            html.Br(),
            html.Br(),
            html.H3('Percentage of Enquires of Prediction Probability',style={'position':'relative','margin':'0px','left':'25%','top':'10%' }),
            dcc.Graph(
                id='pie-plot',
            ),
        ]),
        html.Div(children=[
            html.Br(),
            html.Br(),
            html.Br(),

            dcc.Graph(
                id='dd-output-container',
            ),
        ]),
        html.Div(children=[
            html.Br(),
            html.Br(),
            html.H3('Car Models prefered by Users',style={'position':'relative','margin':'0px','left':'25%','top':'10%' }),
            dcc.Graph(
                id='pie-plot2',
            ),
        ]),
        html.Div(children=[
            html.Br(),
            html.Br(),
            html.Br(),
            html.Div([
                html.Div([
                    html.H3('Lift Chart', style={'position': 'relative', 'left': '13%'}),
                    html.Br(),
                    html.Img(src='data:image/png;base64,{}'.format(test_base64),style={'height':'35%','width':'35%'}),
                ], style={'display' : 'inline', 'padding-left' : '100px'}),
                #html.Img(src='data:image/png;base64,{}'.format(test_base64),style={'height':'35%','width':'35%'}),

                html.Div([
                    html.H3('Confusion Matrix', style={'position': 'relative', 'left': '32%'}),
                    html.Br(),
                    dt.DataTable(
                        style_data={
                            'height' : '180px',
                            'width': '180px',
                            'maxWidth': '180px',
                            'minWidth': '180px',
                            'textAlign' : 'center'
                        },
                        fill_width=False,
                        # id='tb1',
                        data = confusion.to_dict('records'),
                        columns=[{"name": i, "id": i} for i in confusion.columns],
                        # style_data={
                        #     'height':'200px',
                        #     'width': '1px'
                        # }
                    )
                ], style={'display': 'inline', 'float' : 'right', 'position': 'relative', 'right': '10%', 'top' : '20%'}),


            ]
            ),
            ], style={'float' : 'left', 'padding' : '25px 50px 75px'}),
            html.Br(),
            html.Br(),
            html.Br(),
            html.Br(),


     html.Br(),
                html.Br(),
                html.Br(),
        html.Br(),
        #html.Hr(),


                html.Br()





    ],style={'display':'block'}
    )
])




# page_b_layout =html.Div(children=[
#     html.Div([
#         signout
#     ]),
#     html.Br(),
#     html.Br(),
#     html.Br(),
#     html.Div([
#         html.H1(children="NANDI TOYOTA AUTOMOBILES",style={'font-size':'50px'}),
#         html.Br(),
#         html.Br(),
#         html.H2(children="Select the Branch ",style={'position':'relative','left':'13%'}),
#     ],style={'position':'relative','margin':'0px','left':'25%','top':'10%'}),
#     dcc.Dropdown(
#         id='demo-dropdown',
#         options=[
#             {'label': 'Nandi Toyota Utrust Hosur Road-All Purchase', 'value': '1'},
#             {'label': 'Popular Bajaj Kochi-Sales', 'value': '2'},
#             {'label': 'Popular Hyundai Kochi-New Car Sales', 'value': '3'},
#             {'label': 'Nandi Toyota Utrust Hosur Road - Non Trade-in', 'value': '4'},
#             {'label': 'Nandi Toyota Utrust Hosur Road - Trade-in', 'value': '5'}
#         ],
#         value=1,
#         style={'background':'#d5f5dd'}
#     ),
#     html.Div(id='hide',children=[
#         html.Div(children=[
#             html.Br(),
#             html.Br(),
#             html.H3('Percentage of Enquires of Prediction Probability',style={'position':'relative','margin':'0px','left':'25%','top':'10%' }),
#             dcc.Graph(
#                 id='pie-plot',
#             ),
#         ]),
#
#         html.Div(children=[
#             html.Br(),
#             html.Br(),
#             html.Br(),
#
#             dcc.Graph(
#                 id='dd-output-container',
#             ),
#         ]),
#         html.Div(children=[
#             html.Br(),
#             html.Br(),
#             html.H3('Car Models prefered by Users',style={'position':'relative','margin':'0px','left':'25%','top':'10%' }),
#             dcc.Graph(
#                 id='pie-plot2',
#             ),
#         ]),
#
#
#         '''html.Div(children=[
#             html.Br(),
#             #html.Br(),
#
#             #html.H3('Lift Chart',style={'position':'relative','left':'13%'}),
#             html.Br(),
#             html.Br(),
#             html.Div([
#                 html.Div([
#                     html.H3('Lift Chart', style={'position': 'relative', 'left': '13%'}),
#                     html.Br(),
#                     html.Img(src='data:image/png;base64,{}'.format(test_base64),style={'height':'35%','width':'35%'}),
#                 ], style={'display' : 'inline', 'padding-left' : '100px'}),
#                 #html.Img(src='data:image/png;base64,{}'.format(test_base64),style={'height':'35%','width':'35%'}),
#
#                 html.Div([
#                     html.H3('Confusion Matrix', style={'position': 'relative', 'left': '13%'}),
#                     html.Br(),
#                     dt.DataTable(
#                         style_data={
#                             'width': '100px',
#                             'maxWidth': '100px',
#                             'minWidth': '100px',
#                         },
#                         fill_width=False,
#                         # id='tb1',
#                         data=confusion.to_dict('records'),
#                         columns=[{"name": i, "id": i} for i in confusion.columns],
#                         # style_data={
#                         #     'height':'200px',
#                         #     'width': '1px'
#                         # }
#                     )
#                 ], style={'display': 'inline', 'float' : 'right', 'position': 'relative', 'right': '23%'}),
#                 ]),
#             ], style={'float' : 'left'}),
#             html.Br(),
#             html.Br(),
#             html.Br(),
#             html.Br(),
#         # dcc.Upload(
#         #         id='upload-data',
#         #         children=html.Div([
#         #             'Drag and Drop or ',
#         #             html.A('Select Files')
#         #         ]),
#         #         style={
#         #             'width': '100%',
#         #             'height': '60px',
#         #             'lineHeight': '60px',
#         #             'borderWidth': '1px',
#         #             'borderStyle': 'dashed',
#         #             'borderRadius': '5px',
#         #             'textAlign': 'center',
#         #             'margin': '10px'
#         #         },
#         #         # Allow multiple files to be uploaded
#         #         multiple=True
#         #     ),
#         #     html.Div(id='output-data-upload'),
#             # dt.DataTable(
#             #     id='tb2',
#             #     data =MasterTable.to_dict('records'),
#             #     columns=[{"name":i,"id":i,'deletable': True,'renamable': True} for i in MasterTable.columns],
#             #     editable=True
#             # ),
#             # html.Button('Save',id='save-button',n_clicks=0),
#             # html.P(id='save-button-hidden',style={'display':'none'})
#         '''
#
#
#
#
#
#
#
#
#
#
#
#     ],style={'display':'block'}
#     )
# ])
#

def parse_contents(contents, filename, date):
    content_type, content_string = contents.split(',')

    decoded = base64.b64decode(content_string)
    try:
        if 'csv' in filename:
            # Assume that the user uploaded a CSV file
            df = pd.read_csv(io.StringIO(decoded.decode('utf-8')))
            df.to_csv('s.csv')

        elif 'xls' in filename:
            # Assume that the user uploaded an excel file
            df = pd.read_excel(io.BytesIO(decoded))
    except Exception as e:
        print(e)
        return html.Div([
            'There was an error processing this file.'
        ])

    return html.Div([
        html.H5(filename),
        html.H6(datetime.datetime.fromtimestamp(date)),

        dash_table.DataTable(
            data=df.to_dict('records'),
            columns=[{'name': i, 'id': i} for i in df.columns]
        ),

        html.Hr(),  # horizontal line

        # For debugging, display the raw contents provided by the web browser
        html.Div('Raw Content'),
        html.Pre(contents[0:200] + '...', style={
            'whiteSpace': 'pre-wrap',
            'wordBreak': 'break-all'
        })
    ])


@app.callback(Output('output-data-upload', 'children'),
              Input('upload-data', 'contents'),
              State('upload-data', 'filename'),
              State('upload-data', 'last_modified'))
def update_output(list_of_contents, list_of_names, list_of_dates):
    if list_of_contents is not None:
        children = [
            parse_contents(c, n, d) for c, n, d in
            zip(list_of_contents, list_of_names, list_of_dates)]
        return children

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
        df = pd.read_csv("Master_Models_Data.csv")
        return data, columns
    if 'editing-rows-button' in changed_id:
        df = pd.read_csv("Master_Models_Data.csv")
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