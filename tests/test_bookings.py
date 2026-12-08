import requests 

class TestSequence:
    bookingId = {}

def test_get_all_bookings(base_url):
    response = requests.get(f"{base_url}/booking")
    assert response.status_code == 200
    bookings = response.json()
    assert isinstance(bookings, list)
    assert all("bookingid" in id for id in bookings)

def test_auth_token_is_returned(token):
    assert isinstance(token,str)
    assert token

def test_create_booking(base_url):        
    headers = {
            'Content-Type':'application/json',
            'Accept':'application/json'
        }
    payload = {
            'firstname': 'Blorgus',
            'lastname': 'Binbag',
            'totalprice': 250,
            'depositpaid': False,
            'bookingdates': {
                'checkin': '2007-07-07',
                'checkout': '2008-08-08'
            }
        }
    response = requests.post(f"{base_url}/booking", headers=headers, json=payload)
    responseBody = response.json()
    TestSequence.bookingId = responseBody["bookingid"]
    assert response.status_code == 200
    assert responseBody["booking"]["depositpaid"] == False

def test_view_created_booking(base_url):
    response = requests.get(f"{base_url}/booking/{TestSequence.bookingId}")
    responseBody = response.json()
    assert response.status_code == 200
    assert responseBody["firstname"] == "Blorgus"
    assert responseBody["totalprice"] == 250

def test_update_booking(base_url,token):
    headers = {
            'Content-Type':'application/json',
            'Accept':'application/json',
            'Cookie':f'token={token}'
        }
    payload = {
            'firstname': 'Blorgus',
            'lastname': 'Binbag',
            'totalprice': 450,
            'depositpaid': True,
            'bookingdates': {
                'checkin': '2007-07-07',
                'checkout': '2008-08-30'
            }
        }
    response = requests.put(f"{base_url}/booking/{TestSequence.bookingId}", headers=headers, json=payload)
    assert response.status_code == 200
    responseBody = response.json()
    assert responseBody["totalprice"] == 450
    assert responseBody["depositpaid"] == True
    assert responseBody["bookingdates"]["checkout"] == '2008-08-30'

def test_delete_booking(base_url,token):
    headers = {
        'Content-Type':'application/json',
        'Accept':'application/json',
        'Cookie':f'token={token}'
    }
    response = requests.delete(f"{base_url}/booking/{TestSequence.bookingId}", headers=headers)
    assert response.status_code == 201