import allure
import requests


class CompanyApi:
    def __init__(self, url):
        self.url = url

    def get_company_list(self):
        with allure.step("Получить список компаний"):
            resp = requests.get(self.url + '/company/list')
            assert resp.status_code == 200
            return resp.json()

    def get_token(self, user, password):
        creds = {
            "username": user,
            "password": password
        }
        resp = requests.post(self.url + '/auth/login', json=creds)
        assert resp.status_code == 200
        return resp.json()["user_token"]


    ###Create company
    def create_company(self, name, description, is_active):
        company = {
            "name": name,
            "description": description,
            "is_active": is_active
        }
        resp = requests.post(self.url + '/company/create', json=company)
        assert resp.status_code == 201
        return resp.json()

    ##Update company
    def update_company(self, id, new_name, new_descr):
        client_token = self.get_token("harrypotter", "expelliarmus")
        url_with_token = self.url + "/company/update/" + str(id) + "?client_token=" + client_token
        updated_company = {
            "name": new_name,
            "description": new_descr
        }
        resp = requests.patch(url_with_token, json=updated_company)
        assert resp.status_code == 202
        return resp.json()

    ##Delete company
    def delete_company(self, id):
        client_token = self.get_token("harrypotter", "expelliarmus")
        url_with_token = self.url + "/company/" + str(id) + "?client_token=" + client_token
        resp = requests.delete(url_with_token)
        assert resp.status_code == 200


