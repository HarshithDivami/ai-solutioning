from fasthtml.common import *

app, rt = fast_app()

@rt('/')
def get():
    return Div(
        # Header Section
        H1('Welcome to FastHTML Demo', style="color: #333; text-align: center;"),
        Hr(),
        
        # Navigation
        Nav(
            A("Home", href='/', style="margin-right: 15px; color: #007bff ;border: none;text-decoration: none;"),
            A("About", href='/about', style="margin-right: 15px; color: #007bff;border: none;text-decoration: none;"),
            A("Contact", href='/contact', style="margin-right: 15px; color: #007bff;border: none;text-decoration: none;"),
            A("Form Demo", href='/form', style="color: #007bff;border: none;text-decoration: none;"),
            style="padding: 20px; background: #f8f9fa; margin-bottom: 20px;"
        ),
        
        # Main Content
        Main(
            H2('HTML Elements Demo'),
            
            # Paragraphs
            P('This is a paragraph with ', Strong('bold text'), ' and ', Em('italic text'), '.'),
            P('Another paragraph with a ', Code('code snippet'), ' inside.'),
            
            # Lists
            H3('Unordered List'),
            Ul(
                Li('Item 1'),
                Li('Item 2'),
                Li('Item 3')
            ),
            
            H3('Ordered List'),
            Ol(
                Li('First item'),
                Li('Second item'),
                Li('Third item')
            ),
            
            # Links and Buttons
            H3('Links and Buttons'),
            Div(
                A("External Link", href='https://fastht.ml', target='_blank', 
                  style="display: inline-block; padding: 10px; background: #007bff; color: white; text-decoration: none; border-radius: 5px; margin-right: 10px;"),
                Button("Click Me", onclick="alert('Button clicked!')", 
                       style="padding: 10px; background: #28a745; color: white; border: none; border-radius: 5px; cursor: pointer;")
            ),
            
            # Image placeholder
            H3('Image'),
            Img(src='https://onecricketnews.akamaized.net/parth-editor/oc-dashboard/news-images-prod/1711029665754_Work-OC(5).jpg?type=hq', alt='Placeholder Image', style="border-radius: 8px;"),
            
            # Blockquote
            H3('Blockquote'),
            Blockquote(
                P('"The only way to do great work is to love what you do."'),
                Footer('— Steve Jobs'),
                style="border-left: 4px solid #007bff; padding-left: 15px; color: #555;"
            ),
            
            # Table
            H3('Table'),
            Table(
                Thead(
                    Tr(Th('Name'), Th('Age'), Th('City'))
                ),
                Tbody(
                    Tr(Td('John'), Td('25'), Td('New York')),
                    Tr(Td('Jane'), Td('30'), Td('London')),
                    Tr(Td('Bob'), Td('35'), Td('Paris'))
                ),
                style="border-collapse: collapse; width: 100%; margin-top: 10px;",
                **{'class': 'demo-table'}
            ),
            
            style="padding: 20px; max-width: 900px; margin: 0 auto;"
        ),
        
        # Add some CSS
        Style("""
            body { font-family: Arial, sans-serif; margin: 0; padding: 0; background: #fff; }
            .demo-table { border: 1px solid #ddd; }
            .demo-table th, .demo-table td { padding: 10px; border: 1px solid #ddd; text-align: left; }
            .demo-table th { background: #f8f9fa; font-weight: bold; }
        """)
    )

@rt('/about')
def about():
    return Div(
        H1('About Page'),
        Nav(A("← Back to Home", href='/', style="color: #007bff;")),
        Hr(),
        P('This is the about page demonstrating routing in FastHTML.'),
        P('FastHTML makes it easy to build web applications with Python!'),
        style="padding: 20px;"
    )

@rt('/contact')
def contact():
    return Div(
        H1('Contact Page'),
        Nav(A("← Back to Home", href='/', style="color: #007bff;")),
        Hr(),
        H3('Get in Touch'),
        P('Email: ', A('contact@example.com', href='mailto:contact@example.com')),
        P('Phone: +1 (555) 123-4567'),
        style="padding: 20px;"
    )

@rt('/form')
def form_page():
    return Div(
        H1('Form Demo'),
        Nav(A("← Back to Home", href='/', style="color: #007bff;")),
        Hr(),
        Form(
            Div(
                Label('Name:', **{'for': 'name'}),
                Input(type='text', id='name', name='name', placeholder='Enter your name', 
                      style="margin-left: 10px; padding: 5px;")
            ),
            Div(
                Label('Email:', **{'for': 'email'}),
                Input(type='email', id='email', name='email', placeholder='Enter your email', 
                      style="margin-left: 10px; padding: 5px; margin-top: 10px;")
            ),
            Div(
                Label('Message:', **{'for': 'message'}),
                Textarea(id='message', name='message', placeholder='Your message', 
                        style="margin-left: 10px; padding: 5px; margin-top: 10px; display: block; width: 300px; height: 100px;")
            ),
            Button('Submit', type='submit', 
                   style="margin-top: 15px; padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer;"),
            method='post',
            action='/submit'
        ),
        style="padding: 20px;"
    )

@rt('/submit', methods=['POST'])
def submit(name: str, email: str, message: str):
    return Div(
        H1('Form Submitted!'),
        Nav(A("← Back to Home", href='/', style="color: #007bff;")),
        Hr(),
        H3('Thank you for your submission:'),
        P(f'Name: {name}'),
        P(f'Email: {email}'),
        P(f'Message: {message}'),
        style="padding: 20px;"
    )

serve()