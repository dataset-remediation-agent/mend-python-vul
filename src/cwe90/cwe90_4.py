# from flask import Flask, request, jsonify
# import ldap
#
# def ldap_substring():
#     ldap_server = "ldap://localhost"
#     username = request.args.get("username")
#     dc = request.args.get("dc")
#     dc = dc[dc.index("_") + 1:dc.index("-")]
#     dn = "dc={}".format(dc)
#     conn = ldap.initialize(ldap_server)
#     query = f"(uid={username})"
#     result = conn.search_s(dn, ldap.SCOPE_SUBTREE, query)
#
#     return jsonify(data=result)
