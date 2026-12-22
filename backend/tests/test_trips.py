def test_path_and_live_link(client, login):
    _, auth = login("9000000001")
    _, other = login("9000000002")
    trip = client.post("/api/trips/start", headers=auth).get_json()["trip"]
    for latitude in (18.520, 18.521):
        client.post("/api/location", json={"latitude": latitude, "longitude": 73.85}, headers=auth)
    path = client.get(f"/api/trips/{trip['id']}/path", headers=auth).get_json()
    assert len(path["points"]) == 2 and path["distance_km"] > 0.1
    assert client.get(f"/api/trips/{trip['id']}/path", headers=other).status_code == 404

    token = trip["share_url"].rsplit("/", 1)[1]
    assert client.get(f"/live/{token}").status_code == 200
    assert len(client.get(f"/api/share/{token}").get_json()["points"]) == 2
    client.post(f"/api/trips/{trip['id']}/end", headers=auth)
    assert client.get(f"/api/share/{token}").status_code == 404


def test_sos_shares_until_resolved(client, login):
    _, auth = login("9000000001")
    data = client.post("/api/sos/trigger", json={"latitude": 18.52, "longitude": 73.85}, headers=auth).get_json()
    token = data["sos_event"]["message"].rsplit("/", 1)[1]
    assert client.get(f"/api/share/{token}").get_json()["sos_active"]
    client.post(f"/api/sos/{data['sos_event']['id']}/resolve", headers=auth)
    assert client.get(f"/api/share/{token}").status_code == 404
