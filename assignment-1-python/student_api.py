from http.server import BaseHTTPRequestHandler, HTTPServer
import json


students = [
    {"name": "Ananya", "score": 85},
    {"name": "Rahul", "score": 72},
    {"name": "Priya", "score": 91},
    {"name": "Kiran", "score": 68},
    {"name": "Sneha", "score": 88}
]


class StudentAPIHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/students":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            response = json.dumps(students)
            self.wfile.write(response.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()


server = HTTPServer(("127.0.0.1", 8000), StudentAPIHandler)

print("Student API running at http://127.0.0.1:8000/students")

server.serve_forever()