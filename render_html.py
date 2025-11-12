def render_email_template(first_name="Pythonista", last_name="", message="", logo=""):
    """
    Renders an HTML email template with the provided parameters.
    Arguments:
        first_name (str): The recipient's first name.
        last_name (str): The recipient's last name.
        message (str): The main message content in HTML format.
        logo (str): Base64 encoded string of the logo image.
    Returns:
        str: The rendered HTML email template.
    """
    html = f"""\
        <html lang="en">
        <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
        <style>
            body {{
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
            color: #333333;
            background-color: #ffffff;
            }}
            .container {{
            max-width: 600px;
            margin: auto;
            padding: 20px;
            }}
            .logo {{
            text-align: center;
            margin-bottom: 20px;
            }}
            .logo img {{
            width: 150px;
            }}
            /* .content {{
            background-color: #f9f9f9;
            padding: 20px;
            border-radius: 8px;
            }} */
            .content h2 {{
            color: #111111;
            }}
            .content p {{
            line-height: 1.6;
            }}
            .highlight {{
            font-weight: bold;
            }}
            a {{
            color: #007bff;
            text-decoration: none;
            }}
            .footer {{
            text-align: center;
            font-size: 14px;
            margin-top: 30px;
            color: #666;
            }}
            .social-icons {{
            margin-top: 10px;
            }}
            .social-icons img {{
            width: 24px;
            margin: 0 5px;
            vertical-align: middle;
            }}
            @media (max-width: 600px) {{
            .container {{
                padding: 15px;
            }}
            .content {{
                padding: 15px;
            }}
            }}
        </style>
        </head>
        <body>
        <div class="container">
        
            <div class="logo">
            {logo}
            </div>

           {message}

    
        </div>
        </body>
        </html>
    """
    return html

if __name__ == "__main__":
    # Example usage
    email_body = render_email_template(
        first_name="John Doe",
        first_paragraph="We’re happy to inform you that your talk titled <span class='highlight'>Brett Cannon on Python, humans... and packaging</span> has been accepted for PyCon Togo 2025. Congratulations, and thank you for your support!",
        message="<p>As mentioned on our website, due to a limited budget, we’re unable to cover travel, accommodation, or other personal expenses.</p>"
    )
    print(email_body)  # This will print the rendered HTML email template