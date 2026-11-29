# from flask import Flask, request, jsonify
# import ldap
#
#
# class LDAPHandlerStatic:
#     @staticmethod
#     def search(dn, ldap_server, query):
#         conn = ldap.initialize(ldap_server)
#         return conn.search_s(dn, ldap.SCOPE_SUBTREE, query)
#
#
# def ldap_class_static():
#     ldap_server = "ldap://localhost"
#     username = request.args.get("username")
#     dc = request.args.get("dc")
#     dn = "dc={}".format(dc)
#     query = f"(uid={username})"
#     result = LDAPHandlerStatic.search(dn, ldap_server, query)
#
#     return jsonify(data=result)
