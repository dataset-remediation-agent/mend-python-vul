# from flask import Flask, request, jsonify
# import ldap
#
#
# class LDAPHandlerStaticState:
#     dn = None
#
#     @staticmethod
#     def search(ldap_server, query):
#         conn = ldap.initialize(ldap_server)
#         return conn.search_s(LDAPHandlerStaticState.dn, ldap.SCOPE_SUBTREE, query)
#
#
# def ldap_class_static_state():
#     ldap_server = "ldap://localhost"
#     username = request.args.get("username")
#     dc = request.args.get("dc")
#     LDAPHandlerStaticState.dn = "dc={}".format(dc)
#     query = f"(uid={username})"
#     result = LDAPHandlerStaticState.search(ldap_server, query)
#
#     return jsonify(data=result)
