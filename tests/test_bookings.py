import requests 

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
    bookingId = responseBody["bookingid"]
    assert response.status_code == 200
    assert responseBody["booking"]["depositpaid"] == False
