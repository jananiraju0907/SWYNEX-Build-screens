"""Browser tests. Setup: pip install playwright && playwright install chromium. Run: python test.py"""
import csv, pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).parent.resolve()
url = (root / "index.html").as_uri()
results, errors = [], []
def record(i, name, expected, observed, shot):
    results.append([i, name, expected, observed, "PASS" if expected == observed else "FAIL", "output/" + shot])
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": 390, "height": 760})
    pg.on("pageerror", lambda e: errors.append(str(e)))
    snap = lambda n: pg.screenshot(path=str(root / "output" / n))
    text = lambda: pg.inner_text("main")
    pg.goto(url); snap("1-list.png")
    record("T01", "Normal input: list shows all bookings", "24", str(pg.locator(".row").count()), "1-list.png")
    pg.locator(".row", has_text="BOOKING-0001").click(); snap("2-detail.png")
    pg.click("text=Cancel booking"); snap("3-confirm.png")
    pg.click("text=Yes, cancel booking"); snap("4-result.png")
    record("T04", "Cancel a pending booking", "BOOKING-0001 is now cancelled", "BOOKING-0001 is now cancelled" if "BOOKING-0001 is now cancelled" in text() else text(), "4-result.png")
    pg.goto(url + "?test=empty"); snap("5-empty.png")
    record("T02", "Empty input", "empty message, 0 rows", ("empty message" if "input is empty" in text() else "no message") + f", {pg.locator('.row').count()} rows", "5-empty.png")
    pg.goto(url + "?test=missing"); pg.locator(".row", has_text="BOOKING-0001").click(); snap("6-missing.png")
    record("T05", "Missing technician (synthetic)", "shows Missing, 0 action buttons", ("shows Missing" if "Missing" in text() else "hidden") + f", {pg.locator('button.go').count()} action buttons", "6-missing.png")
    pg.goto(url); pg.locator(".row", has_text="BOOKING-0003").click(); snap("7-closed.png")
    record("T03", "Constraint violation: cancel a closed booking", "0 cancel buttons", f"{pg.get_by_role('button', name='Cancel booking').count()} cancel buttons", "7-closed.png")
    record("T06", "Rule rejects closed to cancelled", "rejected", "rejected" if not pg.evaluate("change(BOOKINGS[2],'cancelled').ok") else "allowed", "test.py")
    br.close()
results.sort()
with open(root / "output" / "validation-results.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"]); w.writerows(results)
for r in results: print(r[0], r[4], r[3])
print("page errors:", errors)
