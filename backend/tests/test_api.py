POINT = {"latitude": 18.52, "longitude": 73.85}


def test_routes_are_protected(client, login):
    first_id, _ = login("9000000001")
    _, other = login("9000000002")
    assert client.post("/api/sos/trigger", json=POINT).status_code == 401
    assert client.get(f"/api/location/{first_id}/history", headers=other).status_code == 403
    assert client.get(f"/api/sos/{first_id}/history", headers=other).status_code == 403


def test_sos_returns_whatsapp_links(client, login):
    _, auth = login("9000000001")
    client.post("/api/contacts", json={"name": "Mom", "phone": "9876543210"}, headers=auth)
    data = client.post("/api/sos/trigger", json=POINT, headers=auth).get_json()
    assert data["notifications"]["whatsapp_links"][0]["link"].startswith("https://wa.me/919876543210")


def test_nearby_volunteer_sees_alert_and_responds(client, login):
    _, victim = login("9000000001")
    _, helper = login("9000000002")
    client.application.test_cli_runner().invoke(args=["approve-volunteer", "9000000002"])
    client.put("/api/nearby/volunteer", json={"enabled": True}, headers=helper)
    client.post("/api/location", json=POINT, headers=helper)
    client.post("/api/sos/trigger", json=POINT, headers=victim)
    alerts = client.get("/api/nearby/alerts", headers=helper).get_json()["alerts"]
    assert len(alerts) == 1
    url = f"/api/nearby/alerts/{alerts[0]['id']}"
    assert client.post(url + "/respond", headers=helper).status_code == 200
    assert len(client.get(url + "/responders", headers=victim).get_json()["responders"]) == 1
    assert client.get(url + "/responders", headers=helper).status_code == 404
