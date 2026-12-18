# How to run the project

**Prerequisites:** Python 3.11 or above and git

```bash
git clone https://github.com/BiggestBonk/restful-booker-api-testing-python
cd restful-booker-api-testing-python

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
pytest -v
```

The credentials in `.env.example` are the API's public demo credentials, so there is nothing to sign up for, or anything to hide. Keep `BASE_URL` free of a trailing slash though.

A passing run shows every test marked `PASSED`.

# Why I Built This Project
This project is an automated API test suite for the Restful-Booker API, covering all of its CRUD operations. I built it to recreate an earlier Playwright and TypeScript project in a language I was less familiar with and hadn't used for testing previously. I was surprised by how closely the process mirrored the TypeScript version, but I was caught out a few times by small differences in how Python passes values between tests, and how assertions are structured. Working through those differences gave me a better grasp of Python's semantics, and how pytest fixtures compare with the setup hooks I'm used to using with Playwright.


## Ways It Differed From The TypeScript Version
| Task | TypeScript (Playwright) | Python (pytest) |
| --- | --- | --- |
| Sharing the setup across tests | `test.beforeAll` | Fixtures in `conftest.py` |
| Making assertions| expect(...) | assert |
| Passing variables into strings | `${bookingId}` | f"{bookingId}" |
| Attaching headers and bodies to requests | headers:{...}, data:{...} | headers=headers, json=payload |


## Learnings From Mistakes I Made
1. I recieved a very vague 404 where my requests weren't making it to the endpoint I'd hoped, but it was because I had included a trailing slash in the base_url
2. I wound up getting frustrated by receiving a 403 when I ran my originally ran my update_booking test, but it due to the fact I was treating it the syntax the same as TypeScript, and wasn't passing the headers into the request itself.
3. I accidentally passed data[token] when trying to pass it's value, when in reality I needed to pass data["token"]
4. I made a lot of easy mistakes when creating the CI pipeline, which I wound up making a lot commits to fix. In future, I'll use the GitHub Actions VS code extension to verify my syntax is correct first, and run my tests locally to notice any inconsistencies before committing.
 
## What I Have Done Most Recently
I have created a CI pipeline for this project (as I did for the Playwright iteration) that runs on push/on a schedule, and now understand the key differences between the setup for Python and Playwright (using Typescript) through a bit of trial and error.
