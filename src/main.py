from flask import Flask, request

from cwe22.cwe22_1 import read_file
from cwe22.cwe22_2 import read_file_branching
from cwe22.cwe22_3 import read_file_concat
from cwe22.cwe22_4 import read_file_substring
from cwe22.cwe22_5 import read_file_call_chain
from cwe22.cwe22_6 import read_file_inplace_concat
from cwe22.cwe22_7 import read_file_ternary
from cwe22.cwe22_8 import read_file_class
from cwe22.cwe22_9 import read_file_class_state
from cwe22.cwe22_10 import read_file_class_static
from cwe22.cwe22_11 import read_file_class_static_state

from cwe78.cwe78_1 import command_execution_01
from cwe78.cwe78_2 import command_execution_02
from cwe78.cwe78_3 import command_execution_03
from cwe78.cwe78_4 import command_execution_04
from cwe78.cwe78_5 import command_execution_05
from cwe78.cwe78_6 import command_execution_06
from cwe78.cwe78_7 import command_execution_07
from cwe78.cwe78_8 import command_execution_08
from cwe78.cwe78_9 import command_execution_09
from cwe78.cwe78_10 import command_execution_10
from cwe78.cwe78_11 import command_execution_11


from cwe79.cwe79_1 import response_send_code
from cwe79.cwe79_2 import response_send_code_branching
from cwe79.cwe79_3 import response_send_code_concat
from cwe79.cwe79_4 import response_send_code_substring
from cwe79.cwe79_5 import response_send_code_call_chain
from cwe79.cwe79_6 import response_send_code_inplace_concat
from cwe79.cwe79_7 import response_send_code_ternary
from cwe79.cwe79_8 import response_send_code_class
from cwe79.cwe79_9 import response_send_code_class_state
from cwe79.cwe79_10 import response_send_code_class_static
from cwe79.cwe79_11 import response_send_code_class_static_state


from cwe89.cwe89_1 import pool_query
from cwe89.cwe89_2 import pool_query_branching
from cwe89.cwe89_3 import pool_query_concat
from cwe89.cwe89_4 import pool_query_substring
from cwe89.cwe89_5 import pool_query_call_chain
from cwe89.cwe89_6 import pool_query_inplace_concat
from cwe89.cwe89_7 import pool_query_ternary
from cwe89.cwe89_8 import pool_query_class
from cwe89.cwe89_9 import pool_query_class_state
from cwe89.cwe89_10 import pool_query_class_static
from cwe89.cwe89_11 import pool_query_class_static_state

from cwe90.cwe90_1 import ldap_query
from cwe90.cwe90_2 import ldap_branching
from cwe90.cwe90_3 import ldap_concat
from cwe90.cwe90_4 import ldap_substring
from cwe90.cwe90_5 import ldap_call_chain
from cwe90.cwe90_6 import ldap_inplace_concat
from cwe90.cwe90_7 import ldap_ternary
from cwe90.cwe90_8 import ldap_class
from cwe90.cwe90_9 import ldap_class_state
from cwe90.cwe90_10 import ldap_class_static
from cwe90.cwe90_11 import ldap_class_static_state

from cwe117.cwe117_1 import console_log
from cwe117.cwe117_2 import console_log_branching
from cwe117.cwe117_3 import console_log_concat
from cwe117.cwe117_4 import console_log_substring
from cwe117.cwe117_5 import console_log_call_chain
from cwe117.cwe117_6 import console_log_inplace_concat
from cwe117.cwe117_7 import console_log_ternary
from cwe117.cwe117_8 import console_log_class
from cwe117.cwe117_9 import console_log_class_state
from cwe117.cwe117_10 import console_log_class_static
from cwe117.cwe117_11 import console_log_class_static_state

from cwe502.cwe502_1 import data_loader_01
from cwe502.cwe502_2 import data_loader_02
from cwe502.cwe502_3 import data_loader_03
from cwe502.cwe502_4 import data_loader_04
from cwe502.cwe502_5 import data_loader_05
from cwe502.cwe502_6 import data_loader_06
from cwe502.cwe502_7 import data_loader_07
from cwe502.cwe502_8 import data_loader_08
from cwe502.cwe502_9 import data_loader_09
from cwe502.cwe502_10 import data_loader_10
from cwe502.cwe502_11 import data_loader_11

from cwe601.cwe601_1 import redirect_to_url
from cwe601.cwe601_2 import redirect_to_url_branching
from cwe601.cwe601_3 import redirect_to_url_concat
from cwe601.cwe601_4 import redirect_to_url_substring
from cwe601.cwe601_5 import redirect_to_url_call_chain
from cwe601.cwe601_6 import redirect_to_url_inplace_concat
from cwe601.cwe601_7 import redirect_to_url_ternary
from cwe601.cwe601_8 import redirect_to_url_class
from cwe601.cwe601_9 import redirect_to_url_class_state
from cwe601.cwe601_10 import redirect_to_url_class_static
from cwe601.cwe601_11 import redirect_to_url_class_static_state

from cwe643.cwe643_1 import authenticate_01
from cwe643.cwe643_2 import authenticate_02
from cwe643.cwe643_3 import authenticate_03
from cwe643.cwe643_4 import authenticate_04
from cwe643.cwe643_5 import authenticate_05
from cwe643.cwe643_6 import authenticate_06
from cwe643.cwe643_7 import authenticate_07
from cwe643.cwe643_8 import authenticate_08
from cwe643.cwe643_9 import authenticate_09
from cwe643.cwe643_10 import authenticate_10
from cwe643.cwe643_11 import authenticate_11

from cwe918.cwe918_1 import request_controller_01
from cwe918.cwe918_2 import request_controller_02
from cwe918.cwe918_3 import request_controller_03
from cwe918.cwe918_4 import request_controller_04
from cwe918.cwe918_5 import request_controller_05
from cwe918.cwe918_6 import request_controller_06
from cwe918.cwe918_7 import request_controller_07
from cwe918.cwe918_8 import request_controller_08
from cwe918.cwe918_9 import request_controller_09
from cwe918.cwe918_10 import request_controller_10
from cwe918.cwe918_11 import request_controller_11

app = Flask(__name__)

# CWE-22: Path Traversal

@app.route('/readFile', methods=['GET'])
def handle_read_file():
    return read_file(request)


@app.route('/readFileBranching', methods=['GET'])
def handle_read_file_branching():
    return read_file_branching(request)


@app.route('/readFileConcat', methods=['GET'])
def handle_read_file_concat():
    return read_file_concat(request)


@app.route('/readFileSubstring', methods=['GET'])
def handle_read_file_substring():
    return read_file_substring(request)


@app.route('/readFileCallChain', methods=['GET'])
def handle_read_file_call_chain():
    return read_file_call_chain(request)


@app.route('/readFileInplaceConcat', methods=['GET'])
def handle_read_file_inplace_concat():
    return read_file_inplace_concat(request)


@app.route('/readFileTernary', methods=['GET'])
def handle_read_file_ternary():
    return read_file_ternary(request)


@app.route('/readFileClass', methods=['GET'])
def handle_read_file_class():
    return read_file_class(request)


@app.route('/readFileClassState', methods=['GET'])
def handle_read_file_class_state():
    return read_file_class_state(request)


@app.route('/readFileClassStatic', methods=['GET'])
def handle_read_file_class_static():
    return read_file_class_static(request)


@app.route('/readFileClassStaticState', methods=['GET'])
def handle_read_file_class_static_state():
    return read_file_class_static_state(request)

# CWE-78: OS Command Injection

@app.route('/commandExecution', methods=['GET'])
def handle_command_execution():
    return command_execution_01(request)


@app.route('/commandExecutionConcat', methods=['GET'])
def handle_command_execution_concat():
    return command_execution_03(request)


@app.route('/commandExecutionSubstring', methods=['GET'])
def handle_command_execution_substring():
    return command_execution_04(request)


@app.route('/commandExecutionBranching', methods=['GET'])
def handle_command_execution_branching():
    return command_execution_02(request)


@app.route('/commandExecutionInplaceConcat', methods=['GET'])
def handle_command_execution_inplace_concat():
    return command_execution_06(request)


@app.route('/commandExecutionCallChain', methods=['GET'])
def handle_command_execution_call_chain():
    return command_execution_05(request)


@app.route('/commandExecutionTernary', methods=['GET'])
def handle_command_execution_ternary():
    return command_execution_07(request)


@app.route('/commandExecutionClass', methods=['GET'])
def handle_command_execution_class():
    return command_execution_08(request)


@app.route('/commandExecutionClassState', methods=['GET'])
def handle_command_execution_class_state():
    return command_execution_09(request)


@app.route('/commandExecutionClassStatic', methods=['GET'])
def handle_command_execution_class_static():
    return command_execution_10(request)


@app.route('/commandExecutionClassStaticState', methods=['GET'])
def handle_command_execution_class_static_state():
    return command_execution_11(request)


# CWE-79: Cross-site Scripting

@app.route('/responseSendCode', methods=['GET'])
def handle_response_send_code():
    return response_send_code(request)


@app.route('/responseSendCodeBranching', methods=['GET'])
def handle_response_send_code_branching():
    return response_send_code_branching(request)


@app.route('/responseSendCodeConcat', methods=['GET'])
def handle_response_send_code_concat():
    return response_send_code_concat(request)


@app.route('/responseSendCodeSubstring', methods=['GET'])
def handle_response_send_code_substring():
    return response_send_code_substring(request)


@app.route('/responseSendCodeCallChain', methods=['GET'])
def handle_response_send_code_call_chain():
    return response_send_code_call_chain(request)


@app.route('/responseSendCodeInplaceConcat', methods=['GET'])
def handle_response_send_code_inplace_concat():
    return response_send_code_inplace_concat(request)


@app.route('/responseSendCodeTernary', methods=['GET'])
def handle_response_send_code_ternary():
    return response_send_code_ternary(request)


@app.route('/responseSendCodeClass', methods=['GET'])
def handle_response_send_code_class():
    return response_send_code_class(request)


@app.route('/responseSendCodeClassState', methods=['GET'])
def handle_response_send_code_class_state():
    return response_send_code_class_state(request)


@app.route('/responseSendCodeClassStatic', methods=['GET'])
def handle_response_send_code_class_static():
    return response_send_code_class_static(request)


@app.route('/responseSendCodeClassStaticState', methods=['GET'])
def handle_response_send_code_class_static_state():
    return response_send_code_class_static_state(request)


# CWE-89: SQL Injection

@app.route('/poolQuery', methods=['GET'])
def handle_pool_query():
    return pool_query(request)


@app.route('/poolQueryBranching', methods=['GET'])
def handle_pool_query_branching():
    return pool_query_branching(request)


@app.route('/poolQueryConcat', methods=['GET'])
def handle_pool_query_concat():
    return pool_query_concat(request)


@app.route('/poolQuerySubstring', methods=['POST'])
def handle_pool_query_substring():
    pool_query_substring(request)


@app.route('/poolQueryCallChain', methods=['POST'])
def handle_pool_query_call_chain():
    pool_query_call_chain(request)


@app.route('/poolQueryInplaceConcat', methods=['POST'])
def handle_pool_query_inplace_concat():
    pool_query_inplace_concat(request)


@app.route('/poolQueryTernary', methods=['POST'])
def handle_pool_query_ternary():
    pool_query_ternary(request)


@app.route('/poolQueryClass', methods=['GET'])
def handle_pool_query_class():
    return pool_query_class(request)


@app.route('/poolQueryClassState', methods=['POST'])
def handle_pool_query_class_state():
    pool_query_class_state(request)


@app.route('/poolQueryClassStatic', methods=['POST'])
def handle_pool_query_class_static():
    pool_query_class_static(request)


@app.route('/poolQueryClassStaticState', methods=['POST'])
def handle_pool_query_class_static_state():
    pool_query_class_static_state(request)

# CWE-90: LDAP Injection:


@app.route('/ldapQuery', methods=['GET'])
def handle_ldap_query():
    return ldap_query()


@app.route('/ldapBranching', methods=['GET'])
def handle_ldap_branching():
    return ldap_branching()


@app.route('/ldapConcat', methods=['GET'])
def handle_ldap_concat():
    return ldap_concat()


@app.route('/ldapSubstring', methods=['GET'])
def handle_ldap_substring():
    return ldap_substring()


@app.route('/ldapCallChain', methods=['GET'])
def handle_ldap_call_chain():
    return ldap_call_chain()


@app.route('/ldapInplaceConcat', methods=['GET'])
def handle_ldap_inplace_concat():
    return ldap_inplace_concat()


@app.route('/ldapTernary', methods=['GET'])
def handle_ldap_ternary():
    return ldap_ternary()


@app.route('/ldapClass', methods=['GET'])
def handle_ldap_class():
    return ldap_class()


@app.route('/ldapClassState', methods=['GET'])
def handle_ldap_class_state():
    return ldap_class_state()


@app.route('/ldapClassStatic', methods=['GET'])
def handle_ldap_class_static():
    return ldap_class_static()


@app.route('/ldapClassStaticState', methods=['GET'])
def handle_ldap_class_static_state():
    return ldap_class_static_state()

# CWE-117: Log Injection
@app.route('/consoleLog', methods=['GET'])
def handle_console_log():
    return console_log(request)


@app.route('/consoleLogBranching', methods=['GET'])
def handle_console_log_branching():
    return console_log_branching(request)


@app.route('/consoleLogConcat', methods=['GET'])
def handle_console_log_concat():
    return console_log_concat(request)


@app.route('/consoleLogSubstring', methods=['GET'])
def handle_console_log_substring():
    return console_log_substring(request)


@app.route('/consoleLogCallChain', methods=['GET'])
def handle_console_log_call_chain():
    return console_log_call_chain(request)


@app.route('/consoleLogInplaceConcat', methods=['GET'])
def handle_console_log_inplace_concat():
    return console_log_inplace_concat(request)


@app.route('/consoleLogTernary', methods=['GET'])
def handle_console_log_ternary():
    return console_log_ternary(request)


@app.route('/consoleLogClass', methods=['GET'])
def handle_console_log_class():
    return console_log_class(request)


@app.route('/consoleLogClassState', methods=['GET'])
def handle_console_log_class_state():
    return console_log_class_state(request)


@app.route('/consoleLogClassStatic', methods=['GET'])
def handle_console_log_class_static():
    return console_log_class_static(request)


@app.route('/consoleLogClassStaticState', methods=['GET'])
def handle_console_log_class_static_state():
    return console_log_class_static_state(request)

# CWE-502: Deserialization of Untrusted Data

@app.route('/untrustedData', methods=['GET'])
def handle_untrusted_data():
    return data_loader_01(request)


@app.route('/untrustedDataBranching', methods=['GET'])
def handle_untrusted_data_branching():
    return data_loader_02(request)


@app.route('/untrustedDataSubstring', methods=['GET'])
def handle_untrusted_data_substring():
    return data_loader_04(request)


@app.route('/untrustedConcat', methods=['GET'])
def handle_untrusted_concat():
    return data_loader_03(request)


@app.route('/untrustedDataCallChain', methods=['GET'])
def handle_untrusted_data_call_chain():
    return data_loader_05(request)


@app.route('/untrustedDataInplaceConcat', methods=['GET'])
def handle_untrusted_data_inplace_concat():
    return data_loader_06(request)


@app.route('/untrustedDataTernary', methods=['GET'])
def handle_untrusted_data_ternary():
    return data_loader_07(request)


@app.route('/untrustedDataClass', methods=['GET'])
def handle_untrusted_data_class():
    return data_loader_08(request)


@app.route('/untrustedDataClassState', methods=['GET'])
def handle_untrusted_data_class_state():
    return data_loader_09(request)


@app.route('/untrustedDataClassStatic', methods=['GET'])
def handle_untrusted_data_class_static():
    return data_loader_10(request)


@app.route('/untrustedDataClassStaticState', methods=['GET'])
def handle_untrusted_data_class_static_state():
    return data_loader_11(request)

# CWE-601: Open Redirect

@app.route('/redirectToUrl', methods=['GET'])
def handle_redirect_to_url():
    return redirect_to_url(request)


@app.route('/redirectToUrlBranching', methods=['GET'])
def handle_redirect_to_url_branching():
    return redirect_to_url_branching(request)


@app.route('/redirectToUrlConcat', methods=['GET'])
def handle_redirect_to_url_concat():
    return redirect_to_url_concat(request)


@app.route('/redirectToUrlSubstring', methods=['GET'])
def handle_redirect_to_url_substring():
    return redirect_to_url_substring(request)


@app.route('/redirectToUrlCallChain', methods=['GET'])
def handle_redirect_to_url_call_chain():
    return redirect_to_url_call_chain(request)


@app.route('/redirectToUrlInplaceConcat', methods=['GET'])
def handle_redirect_to_url_inplace_concat():
    return redirect_to_url_inplace_concat(request)


@app.route('/redirectToUrlTernary', methods=['GET'])
def handle_redirect_to_url_ternary():
    return redirect_to_url_ternary(request)


@app.route('/redirectToUrlClass', methods=['GET'])
def handle_redirect_to_url_class():
    return redirect_to_url_class(request)


@app.route('/redirectToUrlClassState', methods=['GET'])
def handle_redirect_to_url_class_state():
    return redirect_to_url_class_state(request)


@app.route('/redirectToUrlClassStatic', methods=['GET'])
def handle_redirect_to_url_class_static():
    return redirect_to_url_class_static(request)


@app.route('/redirectToUrlClassStaticState', methods=['GET'])
def handle_redirect_to_url_class_static_state():
    return redirect_to_url_class_static_state(request)

# CWE-643: XPath Injection


@app.route('/authenticate', methods=['GET'])
def handle_authenticate():
    return authenticate_01(request)


@app.route('/authenticateBranching', methods=['GET'])
def handle_authenticate_branching():
    return authenticate_02(request)


@app.route('/authenticateConcat', methods=['GET'])
def handle_authenticate_concat():
    return authenticate_03(request)


@app.route('/authenticateSubstring', methods=['GET'])
def handle_authenticate_substring():
    return authenticate_04(request)


@app.route('/authenticateCallChain', methods=['GET'])
def handle_authenticate_call_chain():
    return authenticate_05(request)


@app.route('/authenticateInplaceConcat', methods=['GET'])
def handle_authenticate_inplace_concat():
    return authenticate_06(request)


@app.route('/authenticateClass', methods=['GET'])
def handle_authenticate_class():
    return authenticate_08(request)


@app.route('/authenticateClassState', methods=['GET'])
def handle_authenticate_class_state():
    return authenticate_09(request)


@app.route('/authenticateClassStatic', methods=['GET'])
def handle_authenticate_class_static():
    return authenticate_10(request)


@app.route('/authenticateClassStaticState', methods=['GET'])
def handle_authenticate_class_static_state():
    return authenticate_11(request)

# CWE-918: Server-Side Request Forgery


@app.route('/requestForgery', methods=['GET'])
def handle_request_forgery():
    return request_controller_01(request)


@app.route('/requestForgeryBranching', methods=['GET'])
def handle_request_forgery_branching():
    return request_controller_02(request)


@app.route('/requestForgeryConcat', methods=['GET'])
def handle_request_forgery_concat():
    return request_controller_03(request)


@app.route('/requestForgerySubstring', methods=['GET'])
def handle_request_forgery_substring():
    return request_controller_04(request)


@app.route('/requestForgeryCallChain', methods=['GET'])
def handle_request_forgery_call_chain():
    return request_controller_05(request)


@app.route('/requestForgeryInplaceConcat', methods=['GET'])
def handle_request_forgery_inplace_concat():
    return request_controller_06(request)


@app.route('/requestForgeryTernary', methods=['GET'])
def handle_request_forgery_ternary():
    return request_controller_07(request)


@app.route('/requestForgeryClass', methods=['GET'])
def handle_request_forgery_class():
    return request_controller_08(request)


@app.route('/requestForgeryClassState', methods=['GET'])
def handle_request_forgery_class_state():
    return request_controller_09(request)


@app.route('/requestForgeryClassStatic', methods=['GET'])
def handle_request_forgery_class_static():
    return request_controller_10(request)


@app.route('/requestForgeryClassStaticState', methods=['GET'])
def handle_request_forgery_class_static_state():
    return request_controller_11(request)

if __name__ == '__main__':
    app.run(debug=True)
