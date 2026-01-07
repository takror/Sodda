from webob import Request, Response


class SoddaApp:
    def __call__(self, environ, start_response):
        request = Request(environ)
        response = self.handle_request(request)

        return response(environ, start_response)



    def handle_request(self, request):
        user_agent = request.environ.get("HTTP_USER_AGENT", "User Agent topilmadi")

        response = Response()
        response.text = f"Salom do'stim bu user agrnt {user_agent} bo'ladi"

        return response