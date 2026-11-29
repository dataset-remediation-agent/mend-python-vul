class InnerClass:
    @staticmethod
    def static_function(p):
        with open(p, 'r') as file:
            return file.read()


def read_file_class_static(req):
    p = req.args.get('path')
    file = InnerClass.static_function(p)
    return {"file": file}
