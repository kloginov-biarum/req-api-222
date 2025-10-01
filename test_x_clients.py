import allure
import requests

from company_api import CompanyApi

base_url = "http://5.101.50.27:8000"

@allure.feature("Получение списка компаний")
@allure.story("Проверка первой компании в списке")
def test_simple_req():
    response = requests.get(base_url + '/company/list')
    response_body = response.json()
    assert response_body[0]['name'] == "QA Студия 'ТестировщикЪ'"
    assert response.status_code == 200

@allure.feature("Получение списка компаний")
@allure.story("Получение всего списка компаний")
def test_get_list_companies():
    company = CompanyApi(base_url)
    first_company_name = company.get_company_list()[0]['name']
    assert first_company_name == "QA Студия 'ТестировщикЪ'"

###Check that there are more than 3 active companies in the list

@allure.feature("Получение списка компаний")
@allure.story("Получение списка активных компаний")
def test_amount_of_active_companies():
    response = requests.get(base_url + '/company/list')
    response_body = response.json()
    cnt = sum(item.get('is_active') == True for item in response_body)
    assert cnt > 3

@allure.feature("Создание компании")
@allure.story("Успещное создание компании")
def test_success_create_company():
    company = {
        "name": "The Best Company",
        "description": "Best of the best",
        "is_active": True
    }
    resp = requests.post(base_url + '/company/create', json=company)
    assert resp.status_code == 201
    #Check that name from response is equal to sent name
    #Check that description from response is equal to sent description
    #Check that is_active from response is equal to sent is_active
    #Check that id from response is not None



###Check that empty company data leads to:
#422 status code
#Value of  "msg" key in response is "Field required"
@allure.feature("Создание компании")
@allure.story("Создание компании с пустым телом запроса")
def test_empty_body_company():
    resp = requests.post(base_url + '/company/create', json={})
    assert resp.status_code == 400
    assert resp.json().get("detail")[0].get('msg') == 'Field required'

##Send description and is_active fields only, name is missing
#422 status code
#In loc list of "detail" key in response there is "name" value
@allure.feature("Создание компании")
@allure.story("Создание компании с пустым именем")
def test_empty_body_name_company():
    resp = requests.post(f'{base_url}/company/create', json={
        "description": "Best Company",
        "is_active": False
    })

    assert resp.status_code == 422, f"Expected 422, got {resp.status_code}"

    detail = resp.json().get("detail")[0]
    assert "name" in detail.get("loc")
    assert detail.get("msg") == "Field required"



"""
1. Get list of companies
2. Create a new company with valid data
3. Get list of companies
4. Check that the number of companies has increased by one
"""
@allure.feature("Создание компании")
@allure.story("Проверка увеличения количества компаний после создания новой")
def test_create_company1():
    # Get list of companies
    resp_before = requests.get(f'{base_url}/company/list')
    assert resp_before.status_code == 200
    companies_before = resp_before.json()
    count_before = len(companies_before)

    # Create a new company with valid data
    company = {
        "name": "The Best Company",
        "description": "Best Company",
        "is_active": True
    }
    resp_create = requests.post(base_url + '/company/create', json=company)
    assert resp_create.status_code == 201

    # Get list of companies
    resp_after = requests.get(f'{base_url}/company/list')
    assert resp_after.status_code == 200
    companies_after = resp_after.json()
    count_after = len(companies_after)

    # Check that the number of companies has increased by one
    assert count_after == count_before + 1





#Check that status code is 200
#Check that "user_token" is not empty in response
#Check that "role" is "admin" in response
@allure.feature("Авторизация")
@allure.story("Успешный вход пользователя")
def test_login_success():
    user = {
        'username': 'harrypotter',
        'password': 'expelliarmus'
    }
    resp = requests.post(base_url + '/auth/login', json=user)

    # Check that "user_token" is not empty in response
    assert resp.json()["user_token"] is not None
    assert resp.json()["user_token"] != ""

    # Check that status code is 200
    assert resp.status_code == 200

    # Check that "role" is "admin" in response
    assert resp.json()["role"] == "admin"




##Create new Company
##Change company name
##Check that name is changed
@allure.feature("Редактирование компании")
@allure.story("Изменение названия компании")
def test_change_company_name():
    company = CompanyApi(base_url)
    with allure.step("Создать компанию"):
        resp_create = company.create_company("Old Name Company", "Best Company", True)
    with allure.step("Запомнить ID созданной компании"):
        company_id = resp_create.get('id')
    new_name = "New Name Company"
    with allure.step("Изменить название компании"):
        resp_update = company.update_company(company_id, new_name, "Best Company")
    with allure.step("Проверить, что название компании изменилось"):
        assert resp_update.get('name') == new_name

