"""مولّد تلقائياً — مكتبة httpcore لـ APL.

نواة HTTP.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية httpcore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTTPCORE_FUNCS = {
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون": "httpcore.HTTP11Connection",
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_أغلق": "httpcore.HTTP11Connection.close",
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_كان_هاندل_ريكويست": "httpcore.HTTP11Connection.can_handle_request",
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_معلومات": "httpcore.HTTP11Connection.info",
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_هاندل_ريكويست": "httpcore.HTTP11Connection.handle_request",
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_يس_افيلابل": "httpcore.HTTP11Connection.is_available",
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_يس_كلوسيد": "httpcore.HTTP11Connection.is_closed",
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_يس_يدل": "httpcore.HTTP11Connection.is_idle",
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_يملك_منتهي": "httpcore.HTTP11Connection.has_expired",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون": "httpcore.HTTP2Connection",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون_أغلق": "httpcore.HTTP2Connection.close",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون_كان_هاندل_ريكويست": "httpcore.HTTP2Connection.can_handle_request",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون_معلومات": "httpcore.HTTP2Connection.info",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون_هاندل_ريكويست": "httpcore.HTTP2Connection.handle_request",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون_يس_افيلابل": "httpcore.HTTP2Connection.is_available",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون_يس_كلوسيد": "httpcore.HTTP2Connection.is_closed",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون_يس_يدل": "httpcore.HTTP2Connection.is_idle",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون_يملك_منتهي": "httpcore.HTTP2Connection.has_expired",
    "إتش_تي_تي_بي_كور_HTTP_بروكسي": "httpcore.HTTPProxy",
    "إتش_تي_تي_بي_كور_HTTP_بروكسي_إنشاء_كونيكتيون": "httpcore.HTTPProxy.create_connection",
    "إتش_تي_تي_بي_كور_HTTP_كونيكتيون": "httpcore.HTTPConnection",
    "إتش_تي_تي_بي_كور_HTTP_كونيكتيون_أغلق": "httpcore.HTTPConnection.close",
    "إتش_تي_تي_بي_كور_HTTP_كونيكتيون_كان_هاندل_ريكويست": "httpcore.HTTPConnection.can_handle_request",
    "إتش_تي_تي_بي_كور_HTTP_كونيكتيون_معلومات": "httpcore.HTTPConnection.info",
    "إتش_تي_تي_بي_كور_HTTP_كونيكتيون_هاندل_ريكويست": "httpcore.HTTPConnection.handle_request",
    "إتش_تي_تي_بي_كور_HTTP_كونيكتيون_يس_افيلابل": "httpcore.HTTPConnection.is_available",
    "إتش_تي_تي_بي_كور_HTTP_كونيكتيون_يس_كلوسيد": "httpcore.HTTPConnection.is_closed",
    "إتش_تي_تي_بي_كور_HTTP_كونيكتيون_يس_يدل": "httpcore.HTTPConnection.is_idle",
    "إتش_تي_تي_بي_كور_HTTP_كونيكتيون_يملك_منتهي": "httpcore.HTTPConnection.has_expired",
    "إتش_تي_تي_بي_كور_SOCKS_بروكسي": "httpcore.SOCKSProxy",
    "إتش_تي_تي_بي_كور_URL": "httpcore.URL",
    "إتش_تي_تي_بي_كور_أي_IO_باكيند": "httpcore.AnyIOBackend",
    "إتش_تي_تي_بي_كور_أي_IO_باكيند_كونيكت_تكب": "httpcore.AnyIOBackend.connect_tcp",
    "إتش_تي_تي_بي_كور_أي_IO_باكيند_كونيكت_ونيكس_سوكيت": "httpcore.AnyIOBackend.connect_unix_socket",
    "إتش_تي_تي_بي_كور_أي_IO_باكيند_نوم": "httpcore.AnyIOBackend.sleep",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون": "httpcore.AsyncHTTP11Connection",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_اكلوس": "httpcore.AsyncHTTP11Connection.aclose",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_كان_هاندل_ريكويست": "httpcore.AsyncHTTP11Connection.can_handle_request",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_معلومات": "httpcore.AsyncHTTP11Connection.info",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_هاندل_اسينك_ريكويست": "httpcore.AsyncHTTP11Connection.handle_async_request",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_يس_افيلابل": "httpcore.AsyncHTTP11Connection.is_available",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_يس_كلوسيد": "httpcore.AsyncHTTP11Connection.is_closed",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_يس_يدل": "httpcore.AsyncHTTP11Connection.is_idle",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_يملك_منتهي": "httpcore.AsyncHTTP11Connection.has_expired",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون": "httpcore.AsyncHTTP2Connection",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون_اكلوس": "httpcore.AsyncHTTP2Connection.aclose",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون_كان_هاندل_ريكويست": "httpcore.AsyncHTTP2Connection.can_handle_request",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون_معلومات": "httpcore.AsyncHTTP2Connection.info",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون_هاندل_اسينك_ريكويست": "httpcore.AsyncHTTP2Connection.handle_async_request",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون_يس_افيلابل": "httpcore.AsyncHTTP2Connection.is_available",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون_يس_كلوسيد": "httpcore.AsyncHTTP2Connection.is_closed",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون_يس_يدل": "httpcore.AsyncHTTP2Connection.is_idle",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون_يملك_منتهي": "httpcore.AsyncHTTP2Connection.has_expired",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_بروكسي": "httpcore.AsyncHTTPProxy",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_بروكسي_إنشاء_كونيكتيون": "httpcore.AsyncHTTPProxy.create_connection",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_كونيكتيون": "httpcore.AsyncHTTPConnection",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_كونيكتيون_اكلوس": "httpcore.AsyncHTTPConnection.aclose",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_كونيكتيون_كان_هاندل_ريكويست": "httpcore.AsyncHTTPConnection.can_handle_request",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_كونيكتيون_معلومات": "httpcore.AsyncHTTPConnection.info",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_كونيكتيون_هاندل_اسينك_ريكويست": "httpcore.AsyncHTTPConnection.handle_async_request",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_كونيكتيون_يس_افيلابل": "httpcore.AsyncHTTPConnection.is_available",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_كونيكتيون_يس_كلوسيد": "httpcore.AsyncHTTPConnection.is_closed",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_كونيكتيون_يس_يدل": "httpcore.AsyncHTTPConnection.is_idle",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_كونيكتيون_يملك_منتهي": "httpcore.AsyncHTTPConnection.has_expired",
    "إتش_تي_تي_بي_كور_اسينك_SOCKS_بروكسي": "httpcore.AsyncSOCKSProxy",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_بول": "httpcore.AsyncConnectionPool",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_بول_إنشاء_كونيكتيون": "httpcore.AsyncConnectionPool.create_connection",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_بول_اكلوس": "httpcore.AsyncConnectionPool.aclose",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_بول_هاندل_اسينك_ريكويست": "httpcore.AsyncConnectionPool.handle_async_request",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_ينتيرفاك": "httpcore.AsyncConnectionInterface",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_ينتيرفاك_اكلوس": "httpcore.AsyncConnectionInterface.aclose",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_ينتيرفاك_كان_هاندل_ريكويست": "httpcore.AsyncConnectionInterface.can_handle_request",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_ينتيرفاك_معلومات": "httpcore.AsyncConnectionInterface.info",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_ينتيرفاك_يس_افيلابل": "httpcore.AsyncConnectionInterface.is_available",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_ينتيرفاك_يس_كلوسيد": "httpcore.AsyncConnectionInterface.is_closed",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_ينتيرفاك_يس_يدل": "httpcore.AsyncConnectionInterface.is_idle",
    "إتش_تي_تي_بي_كور_اسينك_كونيكتيون_ينتيرفاك_يملك_منتهي": "httpcore.AsyncConnectionInterface.has_expired",
    "إتش_تي_تي_بي_كور_اسينك_موك_باكيند": "httpcore.AsyncMockBackend",
    "إتش_تي_تي_بي_كور_اسينك_موك_باكيند_كونيكت_تكب": "httpcore.AsyncMockBackend.connect_tcp",
    "إتش_تي_تي_بي_كور_اسينك_موك_باكيند_كونيكت_ونيكس_سوكيت": "httpcore.AsyncMockBackend.connect_unix_socket",
    "إتش_تي_تي_بي_كور_اسينك_موك_باكيند_نوم": "httpcore.AsyncMockBackend.sleep",
    "إتش_تي_تي_بي_كور_اسينك_موك_تدفق": "httpcore.AsyncMockStream",
    "إتش_تي_تي_بي_كور_اسينك_موك_تدفق_اقرأ": "httpcore.AsyncMockStream.read",
    "إتش_تي_تي_بي_كور_اسينك_موك_تدفق_اكتب": "httpcore.AsyncMockStream.write",
    "إتش_تي_تي_بي_كور_اسينك_موك_تدفق_اكلوس": "httpcore.AsyncMockStream.aclose",
    "إتش_تي_تي_بي_كور_اسينك_موك_تدفق_بدء_تلس": "httpcore.AsyncMockStream.start_tls",
    "إتش_تي_تي_بي_كور_اسينك_موك_تدفق_جلب_يكسترا_معلومات": "httpcore.AsyncMockStream.get_extra_info",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_باكيند": "httpcore.AsyncNetworkBackend",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_باكيند_كونيكت_تكب": "httpcore.AsyncNetworkBackend.connect_tcp",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_باكيند_كونيكت_ونيكس_سوكيت": "httpcore.AsyncNetworkBackend.connect_unix_socket",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_باكيند_نوم": "httpcore.AsyncNetworkBackend.sleep",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_تدفق": "httpcore.AsyncNetworkStream",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_تدفق_اقرأ": "httpcore.AsyncNetworkStream.read",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_تدفق_اكتب": "httpcore.AsyncNetworkStream.write",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_تدفق_اكلوس": "httpcore.AsyncNetworkStream.aclose",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_تدفق_بدء_تلس": "httpcore.AsyncNetworkStream.start_tls",
    "إتش_تي_تي_بي_كور_اسينك_نيتورك_تدفق_جلب_يكسترا_معلومات": "httpcore.AsyncNetworkStream.get_extra_info",
    "إتش_تي_تي_بي_كور_افتراضي_سل_كونتيكست": "httpcore.default_ssl_context",
    "إتش_تي_تي_بي_كور_اقرأ_خطأ": "httpcore.ReadError",
    "إتش_تي_تي_بي_كور_اقرأ_مهلة": "httpcore.ReadTimeout",
    "إتش_تي_تي_بي_كور_اكتب_خطأ": "httpcore.WriteError",
    "إتش_تي_تي_بي_كور_اكتب_مهلة": "httpcore.WriteTimeout",
    "إتش_تي_تي_بي_كور_بروتوكول_خطأ": "httpcore.ProtocolError",
    "إتش_تي_تي_بي_كور_بروكسي": "httpcore.Proxy",
    "إتش_تي_تي_بي_كور_بروكسي_خطأ": "httpcore.ProxyError",
    "إتش_تي_تي_بي_كور_بول_مهلة": "httpcore.PoolTimeout",
    "إتش_تي_تي_بي_كور_تدفق": "httpcore.stream",
    "إتش_تي_تي_بي_كور_تريو_باكيند": "httpcore.TrioBackend",
    "إتش_تي_تي_بي_كور_تزامن_باكيند": "httpcore.SyncBackend",
    "إتش_تي_تي_بي_كور_تزامن_باكيند_كونيكت_تكب": "httpcore.SyncBackend.connect_tcp",
    "إتش_تي_تي_بي_كور_تزامن_باكيند_كونيكت_ونيكس_سوكيت": "httpcore.SyncBackend.connect_unix_socket",
    "إتش_تي_تي_بي_كور_ريسبونس": "httpcore.Response",
    "إتش_تي_تي_بي_كور_ريسبونس_أغلق": "httpcore.Response.close",
    "إتش_تي_تي_بي_كور_ريسبونس_اريد": "httpcore.Response.aread",
    "إتش_تي_تي_بي_كور_ريسبونس_اقرأ": "httpcore.Response.read",
    "إتش_تي_تي_بي_كور_ريسبونس_اكلوس": "httpcore.Response.aclose",
    "إتش_تي_تي_بي_كور_ريسبونس_تكرار_تدفق": "httpcore.Response.iter_stream",
    "إتش_تي_تي_بي_كور_ريسبونس_يتير_تدفق": "httpcore.Response.aiter_stream",
    "إتش_تي_تي_بي_كور_ريكويست": "httpcore.Request",
    "إتش_تي_تي_بي_كور_ريكويست_2": "httpcore.request",
    "إتش_تي_تي_بي_كور_ريموت_بروتوكول_خطأ": "httpcore.RemoteProtocolError",
    "إتش_تي_تي_بي_كور_كونيكت_خطأ": "httpcore.ConnectError",
    "إتش_تي_تي_بي_كور_كونيكت_مهلة": "httpcore.ConnectTimeout",
    "إتش_تي_تي_بي_كور_كونيكتيون_بول": "httpcore.ConnectionPool",
    "إتش_تي_تي_بي_كور_كونيكتيون_بول_أغلق": "httpcore.ConnectionPool.close",
    "إتش_تي_تي_بي_كور_كونيكتيون_بول_إنشاء_كونيكتيون": "httpcore.ConnectionPool.create_connection",
    "إتش_تي_تي_بي_كور_كونيكتيون_بول_هاندل_ريكويست": "httpcore.ConnectionPool.handle_request",
    "إتش_تي_تي_بي_كور_كونيكتيون_نوت_افيلابل": "httpcore.ConnectionNotAvailable",
    "إتش_تي_تي_بي_كور_كونيكتيون_ينتيرفاك": "httpcore.ConnectionInterface",
    "إتش_تي_تي_بي_كور_كونيكتيون_ينتيرفاك_أغلق": "httpcore.ConnectionInterface.close",
    "إتش_تي_تي_بي_كور_كونيكتيون_ينتيرفاك_كان_هاندل_ريكويست": "httpcore.ConnectionInterface.can_handle_request",
    "إتش_تي_تي_بي_كور_كونيكتيون_ينتيرفاك_معلومات": "httpcore.ConnectionInterface.info",
    "إتش_تي_تي_بي_كور_كونيكتيون_ينتيرفاك_يس_افيلابل": "httpcore.ConnectionInterface.is_available",
    "إتش_تي_تي_بي_كور_كونيكتيون_ينتيرفاك_يس_كلوسيد": "httpcore.ConnectionInterface.is_closed",
    "إتش_تي_تي_بي_كور_كونيكتيون_ينتيرفاك_يس_يدل": "httpcore.ConnectionInterface.is_idle",
    "إتش_تي_تي_بي_كور_كونيكتيون_ينتيرفاك_يملك_منتهي": "httpcore.ConnectionInterface.has_expired",
    "إتش_تي_تي_بي_كور_لوكال_بروتوكول_خطأ": "httpcore.LocalProtocolError",
    "إتش_تي_تي_بي_كور_مهلة_استثناء": "httpcore.TimeoutException",
    "إتش_تي_تي_بي_كور_موك_باكيند": "httpcore.MockBackend",
    "إتش_تي_تي_بي_كور_موك_باكيند_كونيكت_تكب": "httpcore.MockBackend.connect_tcp",
    "إتش_تي_تي_بي_كور_موك_باكيند_كونيكت_ونيكس_سوكيت": "httpcore.MockBackend.connect_unix_socket",
    "إتش_تي_تي_بي_كور_موك_باكيند_نوم": "httpcore.MockBackend.sleep",
    "إتش_تي_تي_بي_كور_موك_تدفق": "httpcore.MockStream",
    "إتش_تي_تي_بي_كور_موك_تدفق_أغلق": "httpcore.MockStream.close",
    "إتش_تي_تي_بي_كور_موك_تدفق_اقرأ": "httpcore.MockStream.read",
    "إتش_تي_تي_بي_كور_موك_تدفق_اكتب": "httpcore.MockStream.write",
    "إتش_تي_تي_بي_كور_موك_تدفق_بدء_تلس": "httpcore.MockStream.start_tls",
    "إتش_تي_تي_بي_كور_موك_تدفق_جلب_يكسترا_معلومات": "httpcore.MockStream.get_extra_info",
    "إتش_تي_تي_بي_كور_نيتورك_باكيند": "httpcore.NetworkBackend",
    "إتش_تي_تي_بي_كور_نيتورك_باكيند_كونيكت_تكب": "httpcore.NetworkBackend.connect_tcp",
    "إتش_تي_تي_بي_كور_نيتورك_باكيند_كونيكت_ونيكس_سوكيت": "httpcore.NetworkBackend.connect_unix_socket",
    "إتش_تي_تي_بي_كور_نيتورك_باكيند_نوم": "httpcore.NetworkBackend.sleep",
    "إتش_تي_تي_بي_كور_نيتورك_تدفق": "httpcore.NetworkStream",
    "إتش_تي_تي_بي_كور_نيتورك_تدفق_أغلق": "httpcore.NetworkStream.close",
    "إتش_تي_تي_بي_كور_نيتورك_تدفق_اقرأ": "httpcore.NetworkStream.read",
    "إتش_تي_تي_بي_كور_نيتورك_تدفق_اكتب": "httpcore.NetworkStream.write",
    "إتش_تي_تي_بي_كور_نيتورك_تدفق_بدء_تلس": "httpcore.NetworkStream.start_tls",
    "إتش_تي_تي_بي_كور_نيتورك_تدفق_جلب_يكسترا_معلومات": "httpcore.NetworkStream.get_extra_info",
    "إتش_تي_تي_بي_كور_نيتورك_خطأ": "httpcore.NetworkError",
    "إتش_تي_تي_بي_كور_وريجين": "httpcore.Origin",
    "إتش_تي_تي_بي_كور_ونسوبورتيد_بروتوكول": "httpcore.UnsupportedProtocol",
}

HTTPCORE_CONSTS = {
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_MAX_ينكومبليت_EVENT_SIZE": "httpcore.HTTP11Connection.MAX_INCOMPLETE_EVENT_SIZE",
    "إتش_تي_تي_بي_كور_HTTP_11_كونيكتيون_READ_NUM_BYTES": "httpcore.HTTP11Connection.READ_NUM_BYTES",
    "إتش_تي_تي_بي_كور_HTTP_2_كونيكتيون_READ_NUM_BYTES": "httpcore.HTTP2Connection.READ_NUM_BYTES",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_MAX_ينكومبليت_EVENT_SIZE": "httpcore.AsyncHTTP11Connection.MAX_INCOMPLETE_EVENT_SIZE",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_11_كونيكتيون_READ_NUM_BYTES": "httpcore.AsyncHTTP11Connection.READ_NUM_BYTES",
    "إتش_تي_تي_بي_كور_اسينك_HTTP_2_كونيكتيون_READ_NUM_BYTES": "httpcore.AsyncHTTP2Connection.READ_NUM_BYTES",
}

IMPORT_MODULES = ['httpcore']
IMPORT_CHECK = r"(?<![\w.])(?:httpcore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTTPCORE_HELP = [
    "# httpcore - نواة HTTP",
]

_HTTPCORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _httpcore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTTPCORE_CONSTS:
        return HTTPCORE_CONSTS[word]
    if word in HTTPCORE_FUNCS:
        return HTTPCORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTTPCORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTTPCORE_TOKEN.sub(_httpcore_replace, text)
