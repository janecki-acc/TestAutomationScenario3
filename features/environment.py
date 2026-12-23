from conftest import create_driver


def before_scenario(context, scenario):
    context.driver = create_driver()


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()
