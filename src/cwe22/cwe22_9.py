class InnerClass:
    def __init__(self, p):
        self.p = p

    def class_function(self):
        with open(self.p, 'r') as file:
            return file.read()


def read_file_class_state(req):
    p = req.args.get('path')
    cl = InnerClass(p)
    file = cl.class_function()
    return {"file": file}
