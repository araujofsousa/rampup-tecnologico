import pandas as pd
import requests 


def get_data(cep):  

    endpoint = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        response = requests.get(endpoint, timeout = 10)

        if response.status_code == 200: # 200 é o status code para sucesso
            return response.json()
        else:
            print(f"Erro ao buscar CEP {cep} : {response.status_code}")
            return None  
                  
    except requests.exceptions.ConnectionError as e:
        print(f"Erro de conexão para o CEP {cep}: {e}")
        return None
    except requests.exceptions.Timeout as e:
        print(f"Timeout para CEP {cep} : {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Erro na requisição do CEO {cep} : {e}")
        return None


users = pd.read_csv("01-bronze-raw/users.csv")

cep_list = users['cep'].tolist()

cep_info_list = []

for cep in cep_list:
    cep_clean = cep.replace("-", "")
    cep_info = get_data(cep_clean)
    print(cep_info)

    if "erro" in cep_info:
        continue
    cep_info_list.append(cep_info)

cep_info_df = pd.DataFrame(cep_info_list)

cep_info_df.to_csv("01-bronze-raw/cep_info.csv", index = False)


  