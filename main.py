from fasthtml.common import *

app,rt = fast_app()

@rt('/')
def get(): 
    return Div(
        H1('Hello World!'),
        A("Go to Change Page", href='/change', style="display: inline-block; padding: 10px; background: #007bff; color: white; text-decoration: none; border-radius: 5px;")
    )

@rt('/change')
def change(): 
    return Div(
        H1('Content Changed!'),
        P('You are now on the /change route'),
        A("Go Back Home", href='/', style="display: inline-block; padding: 10px; background: #28a745; color: white; text-decoration: none; border-radius: 5px;")
    )

serve()