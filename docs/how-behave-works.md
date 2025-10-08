---
tags:
  - BDD
  - Behave
---

# How Behave works

> *Behavior-driven development (or BDD) is an agile software development technique that encourages collaboration between developers, QA and non-technical or business participants in a software project.* - [Behave Documentation](https://behave.readthedocs.io/en/latest/)

## [The Gherkin language](https://behave.readthedocs.io/en/latest/philosophy/#the-gherkin-language)


## [Fixture](https://behave.readthedocs.io/en/latest/fixtures/)

**Fixtures are reusable setup and teardown functions that help manage test environments and resources. They are particularly useful for preparing the test environment before tests run and cleaning up afterward.**

Behave provides `@fixture` decorator (from `behave.fixture`), which can be used in conjunction with `use_fixture()` or `use_fixture_by_tag()`.

The example below demonstrates how to create a fixture for managing a database connection and use it in the `before_all` hook:

```python
# environment.py
from behave import fixture, use_fixture

@fixture
def database_fixture(context, *args, **kwargs):
    print("Create Database Connection")
    context.db = "fake_connection"
    yield context.db
    print("Close Database Connection")
    context.db = None

def before_all(context):
    use_fixture(database_fixture, context)
```

The example below demonstrates how to create a fixture for managing a browser instance and register it to be used before scenarios tagged with `@fixture.browser.chrome`:

```python
# environment.py
from behave import fixture, use_fixture_by_tag

@fixture
def browser_chrome(context):
    print("啟動 Chrome 瀏覽器")
    context.browser = "chrome"
    yield context.browser
    print("關閉 Chrome 瀏覽器")
    context.browser = None

fixture_registry = {
    "fixture.browser.chrome": browser_chrome,
}

def before_tag(context, tag):
    if tag in fixture_registry:
        return use_fixture_by_tag(tag, context, fixture_registry)
```

```feature
Feature: Web Login

  @fixture.browser.chrome
  Scenario: Test login using Chrome
    Given I open the login page
    When I enter username and password
    Then I should successfully log in
```

use_fixture_by_tag

## [Environment Controls](https://behave.readthedocs.io/en/latest/tutorial/#environmental-controls)

In Behave, `environment.py` is a special configuration/hooks file used to control the behavior of tests at different stages.

When you run behave tests, it automatically detects and executes the functions defined in `environment.py`. These functions correspond to various stages in the test lifecycle, allowing you to perform additional actions before/after tests start, before/after each feature, before/after each scenario, and before/after each step

Common use cases include:

- Initializing/cleaning up resources: e.g., setting up test database connections, clearing caches, starting/stopping test servers.
- Setting global parameters: sharing information during tests using userdata or context.
- Automatic screenshots or logging errors: e.g., automatically taking screenshots or outputting additional logs when a test step fails.

Supported functions in `environment.py` include:

- `before_all(context)`: Executed once before all tests start.
- `after_all(context)`: Executed once after all tests finish.
- `before_feature(context, feature)`: Executed before each feature starts.
- `after_feature(context, feature)`: Executed after each feature finishes.
- `before_scenario(context, scenario)`: Executed before each scenario starts.
- `after_scenario(context, scenario)`: Executed after each scenario finishes.
- `before_step(context, step)`: Executed before each step starts.
- `after_step(context, step)`: Executed after each step finishes.
- `before_tag(context, tag)`: Executed before each tag is processed.
- `after_tag(context, tag)`: Executed after each tag is processed.

!!! info "What's the Difference Between `Background` in `*.feature` and `before_scenario()` in `environment.py`?"
    - `Background` is used to define common steps that should be executed before each scenario within a specific feature file. It is part of the Gherkin syntax and is defined in the `.feature` files.
    - `before_scenario()` is a hook function defined in `environment.py` that runs before every scenario across all feature files. It is used for setup tasks that need to be performed regardless of the specific feature or scenario.
    - `before_scenario()` will execute before the `Background` steps, allowing you to set up any necessary context or state before the scenario-specific steps are run.

## [Tags](https://behave.readthedocs.io/en/latest/tag_expressions/)

In behave, the primary function of tags is to **filter and control which tests to execute**. Its usage is similar to a "labeling system," allowing you to quickly select which tests to run or skip for specific scenarios or features.

Real world use case could look like this:

```feature title="features/login.feature"
Feature: User login

  @smoke @regression
  Scenario: User can login with correct credentials
    Given I am on the login page
    When I enter valid username and password
    Then I should see the dashboard

  @wip
  Scenario: User cannot login with incorrect password
    Given I am on the login page
    When I enter valid username and invalid password
    Then I should see an error message

  @slow
  Scenario: Login session persists across browser restarts
    Given I am logged in
    When I restart the browser
    Then I should still be logged in
```

We have three scenarios, each tagged with different labels. You can run specific tagged scenarios using the `--tags` option with the `behave` command.

To run only the smoke tests:

```bash
behave --tags=@smoke
```

To run all tests except those marked as work-in-progress (wip):

```bash
behave --tags="~@wip"
```

To run tests that are tagged as slow but not work-in-progress:

```bash
behave --tags=@slow --tags="~@wip"
```

## [Userdata](https://behave.readthedocs.io/en/latest/userdata/)

**The userdata functionality allows a user to specify owm parameters and values (or more complex configuration data) to the test run.**

The main purpose of user data is to **allow you to pass custom parameters when running tests**, so that the tests can be **dynamically adjusted** based on different environments or requirements.

Common use cases include:

- switching test environments
- API keys or test accounts
- dynamically controlling test behavior

There are three methods to supply userdata:

- Via command-line parameters: using `-D name=value` or `--define name=value` syntax
- Through behave [configuration files](https://behave.readthedocs.io/en/latest/behave/#configuration-files) (like `.behaverc`, `behave.ini`, `setup.cfg`, `tox.ini`, or `pyproject.toml`) in the `[behave.userdata]` section
- Programmatically within the `before_all()` hook function

```python
def before_all(context):
    browser = context.config.userdata.get("browser", "chrome")
    setup_browser(browser)
```
