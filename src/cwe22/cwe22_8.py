class InnerClass:
    def class_function(self, p):
        with open(p, 'r') as file:
            return file.read()


def read_file_class(req):
    path = req.args.get('path')
    cl = InnerClass()
    file = cl.class_function(path)
    return {"file": file}
