import os
import json
from http.server import HTTPServer, SimpleHTTPRequestHandler
import mimetypes

# Import existing chatbot logic
from chatbot import parse_intent, responses

class ChatbotHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.dirname(os.path.abspath(__file__)), **kwargs)

    def do_POST(self):
        if self.path == '/api/chat':
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length > 0:
                try:
                    post_data = self.rfile.read(content_length)
                    data = json.loads(post_data.decode('utf-8'))
                    user_input = data.get('message', '')
                    
                    # Parse intent using the existing EdTech function
                    intent = parse_intent(user_input)
                    
                    # Get response based on intent (handling exit appropriately)
                    if intent == "exit":
                        response = responses.get("goodbye", "Shutting down the terminal interface. Goodbye!")
                    else:
                        response = responses.get(intent, responses.get("unknown", "Unknown command."))
                        
                    # Send response
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({'response': response}).encode('utf-8'))
                except Exception as e:
                    self.send_error(500, f"Internal Server Error: {str(e)}")
            else:
                self.send_error(400, "Bad Request: No content")
        else:
            self.send_error(404, "Not Found")

def run(server_class=HTTPServer, handler_class=ChatbotHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f"Starting EdTech web interface on port {port}...")
    print(f"Open http://localhost:{port} in your browser.")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    httpd.server_close()
    print("Server stopped.")

if __name__ == '__main__':
    # Ensure mimetypes are correctly read for windows
    mimetypes.init()
    mimetypes.add_type('application/javascript', '.js')
    mimetypes.add_type('text/css', '.css')
    run()
