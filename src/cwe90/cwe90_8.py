# from flask import Flask, request, jsonify
# import ldap
#
#
# class LDAPHandler:
#     def search(self, dn, ldap_server, query):
#         conn = ldap.initialize(ldap_server)
#         return conn.search_s(dn, ldap.SCOPE_SUBTREE, query)
#
#
# def ldap_class():
#     ldap_server = "ldap://localhost"
#     username = request.args.get("username")
#     dc = request.args.get("dc")
#     dn = "dc={}".format(dc)
#     query = f"(uid={username})"
#     handler = LDAPHandler()
#     result = handler.search(dn, ldap_server, query)
#
#     return jsonify(data=result)
