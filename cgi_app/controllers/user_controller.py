from cgi_request import CgiRequest


class UserController:
    def __init__(self, request: CgiRequest):
        self.request = request

    def index(self):
        return self.request.to_dict()

    def do_get(self):
        return self.index()

    def action(self):
        return self.request.to_dict()
