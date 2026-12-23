from conftest import create_driver


def before_scenario(context, scenario):
    context.driver = create_driver()


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()

def before_all(context):
    context.step_results = []


def after_step(context, step):
    status = step.status.name.upper()
    context.step_results.append({
        "name": step.name,
        "status": status
    })


def after_all(context):
    print("\n========== SALESFORCE E2E TEST RESULTS ==========\n")

    passed = 0
    failed = 0

    for index, result in enumerate(context.step_results, start=1):
        status = result["status"]

        if status == "PASSED":
            passed += 1
        elif status == "FAILED":
            failed += 1

        print(f"{index:02d}. {result['name']:<55} {status}")

    print("\n===============================================")
    print(f"TOTAL: {len(context.step_results)} | PASSED: {passed} | FAILED: {failed}")
    print("===============================================\n")
