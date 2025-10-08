from behave import fixture, use_fixture

@fixture
def db_fixture(context, *args, **kwargs):
    print("建立資料庫連線")
    context.db = "fake_connection"
    yield context.db
    print("關閉資料庫連線")
    context.db = None

def before_all(context):
    use_fixture(db_fixture, context)
    print("測試開始：建立資料庫連線")
    context.db_conn = "fake_connection"  # 模擬 DB 連線

def after_all(context):
    print("測試結束：關閉資料庫連線")
    context.db_conn = None

def before_scenario(context, scenario):
    print(f"開始測試情境: {scenario.name}")

def after_scenario(context, scenario):
    if scenario.status == "failed":
        print(f"⚠️ 測試失敗: {scenario.name}")
    else:
        print(f"✅ 測試成功: {scenario.name}")