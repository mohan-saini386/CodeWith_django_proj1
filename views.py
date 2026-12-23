from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

# def test( request, x):
#     return HttpResponse(f" Hello  {x} ")

# def dy( request , y):
#     return HttpResponse( f" hiiiii {y} ")

# def index1( request ):
#     return HttpResponse( "Hello, this is a index1 view. ")

# def index2( request ):
#     return HttpResponse( "Hello, this is a index2 view. ")

# def index3( request ):
#     return HttpResponse( "Hello, this is a index3 view. ")

# def index4( request ):
#     return HttpResponse( "Hello, this is a index4 view. ")





# def home(req):
#     return render(req, "base.html")

# def about(req):
#     return HttpResponse("""
# <!DOCTYPE html>
# <html>
# <head>
#     <title>About Us | Online Voting System</title>

#     <style>
#         body {
#             font-family: Arial, sans-serif;
#             margin: 0;
#             background-color: #f2f4f8;
#             color: #333;
#         }

#         header {
#             background-color: #1e3a8a;
#             color: white;
#             text-align: center;
#             padding: 25px;
#         }

#         nav {
#             background-color: #172554;
#             padding: 15px;
#             text-align: center;
#         }

#         nav a {
#             color: white;
#             text-decoration: none;
#             margin: 15px;
#         }

#         nav a:hover {
#             color: #93c5fd;
#         }

#         .container {
#             max-width: 850px;
#             margin: 40px auto;
#             padding: 30px;
#             background-color: white;
#             border-radius: 10px;
#             box-shadow: 0 3px 12px rgba(0,0,0,0.1);
#         }

#         h1, h2 {
#             color: #1e3a8a;
#         }

#         p {
#             line-height: 1.8;
#             font-size: 16px;
#             color: #555;
#         }

#         .feature {
#             background-color: #eff6ff;
#             padding: 15px;
#             margin: 15px 0;
#             border-left: 5px solid #2563eb;
#             border-radius: 5px;
#         }

#         footer {
#             background-color: #172554;
#             color: white;
#             text-align: center;
#             padding: 15px;
#             margin-top: 40px;
#         }

#         @media (max-width: 600px) {
#             .container {
#                 margin: 20px;
#                 padding: 20px;
#             }

#             nav a {
#                 display: inline-block;
#                 margin: 8px;
#             }
#         }
#     </style>
# </head>

# <body>

#     <header>
#         <h1>About Our Voting System</h1>
#         <p>Making Voting Simple and Accessible</p>
#     </header>

#     <nav>
#         <a href="/">Home</a>
#         <a href="/about/">About</a>
#         <a href="/vote/">Vote</a>
#         <a href="/login/">Login</a>
#         <a href="/register/">Register</a>
#     </nav>

#     <div class="container">

#         <h2>Who We Are</h2>

#         <p>
#             Welcome to our Online Voting System. Our platform is
#             designed to make the voting process simple, convenient
#             and accessible through a digital platform.
#         </p>

#         <h2>Our Mission</h2>

#         <p>
#             Our mission is to provide a user-friendly voting
#             platform where eligible voters can participate in
#             elections and express their choices conveniently.
#         </p>

#         <h2>Why Choose Our Platform?</h2>

#         <div class="feature">
#             <h3>Easy to Use</h3>
#             <p>Simple and user-friendly interface for voters.</p>
#         </div>

#         <div class="feature">
#             <h3>Convenient Voting</h3>
#             <p>Access the voting platform online from supported devices.</p>
#         </div>

#         <div class="feature">
#             <h3>Voter Authentication</h3>
#             <p>Registered voters can log in before participating in voting.</p>
#         </div>

#         <div class="feature">
#             <h3>One Vote Per Voter</h3>
#             <p>The system is designed to prevent duplicate voting.</p>
#         </div>

#         <h2>Our Vision</h2>

#         <p>
#             We aim to develop a reliable and accessible digital
#             voting platform that encourages participation and
#             makes the voting experience easier.
#         </p>

#         <h2>Thank You!</h2>

#         <p>
#             Thank you for visiting our Online Voting System.
#             Your participation and your vote matter!
#         </p>

#     </div>

#     <footer>
#         <p style="color:white;">
#             © 2026 Online Voting System | All Rights Reserved
#         </p>
#     </footer>

# </body>
# </html>
# """)

# def contact(req):
#     return HttpResponse ("""
# <!DOCTYPE html>
# <html>
# <head>
#     <title>Contact Us | Online Voting System</title>

#     <style>
#         * {
#             margin: 0;
#             padding: 0;
#             box-sizing: border-box;
#         }

#         body {
#             font-family: Arial, sans-serif;
#             background-color: #f2f4f8;
#         }

#         header {
#             background-color: #1e3a8a;
#             color: white;
#             text-align: center;
#             padding: 25px;
#         }

#         nav {
#             background-color: #172554;
#             padding: 15px;
#             text-align: center;
#         }

#         nav a {
#             color: white;
#             text-decoration: none;
#             margin: 15px;
#         }

#         nav a:hover {
#             color: #60a5fa;
#         }

#         .container {
#             max-width: 900px;
#             margin: 40px auto;
#             display: flex;
#             gap: 30px;
#             padding: 20px;
#             flex-wrap: wrap;
#         }

#         .contact-info, .contact-form {
#             background: white;
#             padding: 30px;
#             border-radius: 10px;
#             flex: 1;
#             min-width: 280px;
#             box-shadow: 0 3px 12px rgba(0,0,0,0.1);
#         }

#         h2 {
#             color: #1e3a8a;
#             margin-bottom: 20px;
#         }

#         .contact-info p {
#             margin: 20px 0;
#             color: #444;
#             line-height: 1.6;
#         }

#         label {
#             display: block;
#             margin: 12px 0 6px;
#             color: #333;
#         }

#         input, textarea {
#             width: 100%;
#             padding: 12px;
#             border: 1px solid #ccc;
#             border-radius: 5px;
#             font-size: 15px;
#         }

#         textarea {
#             height: 120px;
#             resize: vertical;
#         }

#         button {
#             background-color: #2563eb;
#             color: white;
#             padding: 12px 25px;
#             border: none;
#             border-radius: 5px;
#             margin-top: 15px;
#             cursor: pointer;
#             font-size: 16px;
#         }

#         button:hover {
#             background-color: #1e40af;
#         }

#         footer {
#             background-color: #172554;
#             color: white;
#             text-align: center;
#             padding: 18px;
#             margin-top: 30px;
#         }
#     </style>
# </head>

# <body>

#     <header>
#         <h1>Online Voting System</h1>
#         <p>Contact Us</p>
#     </header>

#     <nav>
#         <a href="/">Home</a>
#         <a href="/about/">About</a>
#         <a href="/vote/">Vote</a>
#         <a href="/contact/">Contact</a>
#     </nav>

#     <div class="container">

#         <!-- Contact Information -->
#         <div class="contact-info">

#             <h2>Get In Touch</h2>

#             <p>
#                 Have questions or facing any problems
#                 with our voting system? Feel free to contact us.
#             </p>

#             <p>📧 Email: support@votingsystem.com</p>

#             <p>📞 Phone: +91 9876543210</p>

#             <p>📍 Address: India</p>

#             <p>
#                 Our support team is here to help you
#                 with your queries.
#             </p>

#         </div>

#         <!-- Contact Form 
#         <div class="contact-form">

#             <h2>Send Us a Message</h2>

#             <form method="POST">

#                 {% csrf_token %}

#                 <label>Your Name</label>
#                 <input type="text" name="name"
#                        placeholder="Enter your name" required>

#                 <label>Your Email</label>
#                 <input type="email" name="email"
#                        placeholder="Enter your email" required>

#                 <label>Subject</label>
#                 <input type="text" name="subject"
#                        placeholder="Enter subject" required>

#                 <label>Message</label>
#                 <textarea name="message"
#                           placeholder="Write your message here..."
#                           required></textarea>

#                 <button type="submit">Send Message</button>

#             </form>

#         </div>

#         -->

#     </div>

#     <footer>
#         <p>© 2026 Online Voting System | All Rights Reserved</p>
#     </footer>

# </body>
# </html>
# """)


def Home(req):
   return render (req, "Home.html")

def about(req):
    return render (req, "about.html")

def contact(req):
    return render (req, "contact.html")
