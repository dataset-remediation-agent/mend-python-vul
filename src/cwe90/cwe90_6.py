# from flask import Flask, request, jsonify
# import ldap
#
#
# def ldap_inplace_concat():
#     ldap_server = "ldap://localhost"
#     username = request.args.get("username")
#     dc = request.args.get("dc")
#     dn = "dc={}".format(dc + "extra")
#     conn = ldap.initialize(ldap_server)
#     query = f"(uid={username})"
#     result = conn.search_s(dn, ldap.SCOPE_SUBTREE, query)
#
#     return jsonify(data=result)
