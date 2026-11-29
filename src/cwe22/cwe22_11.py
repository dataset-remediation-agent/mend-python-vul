class InnerClass:
    path_var = None

    @staticmethod
    def static_function():
        if InnerClass.path_var is None:
            raise ValueError("path_var is not set")
        with open(InnerClass.path_var, 'r') as file:
            return file.read()


def read_file_class_static_state(req):
    InnerClass.path_var = req.args.get('path')
    file = InnerClass.static_function()
    return {"file": file}
