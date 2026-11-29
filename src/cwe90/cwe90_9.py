# from flask import Flask, request, jsonify
# import ldap
#
#
# class LDAPHandlerStateful:
#     def __init__(self, ldap_server):
#         self.ldap_server = ldap_server
#
#     def search(self, dn, query):
#         conn = ldap.initialize(self.ldap_server)
#         return conn.search_s(dn, ldap.SCOPE_SUBTREE, query)
#
#
# def ldap_class_state():
#     ldap_server = "ldap://localhost"
#     username = request.args.get("username")
#     dc = request.args.get("dc")
#     dn = "dc={}".format(dc)
#     query = f"(uid={username})"
#     handler = LDAPHandlerStateful(ldap_server)
#     result = handler.search(dn, query)
#
#     return jsonify(data=result)
