# from flask import Flask, request, jsonify
# import ldap
#
#
# def inner_call(dn, ldap_server, query):
#     conn = ldap.initialize(ldap_server)
#     return conn.search_s(dn, ldap.SCOPE_SUBTREE, query)
#
#
# def ldap_call_chain():
#     ldap_server = "ldap://localhost"
#     username = request.args.get("username")
#     dc = request.args.get("dc")
#     dn = "dc={}".format(dc)
#     query = f"(uid={username})"
#     result = inner_call(dn, ldap_server, query)
#
#     return jsonify(data=result)
