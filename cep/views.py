from django.shortcuts import render
import requests

def buscar_cep(request):
    dados = {}

    if request.method == "POST":
        cep = request.POST.get("cep")


        url = f"https://viacep.com.br/ws/{cep}/json/"

        response = requests.get(url)

        print(response.json())

        dic_response = response.json()
        dados = {
            "cep" : cep,
            "logradouro" : dic_response.get("logradouro", ""),
            "complemento" : dic_response.get("complemento", ""),
            "unidade" : dic_response.get("unidade", ""),
            "bairro" : dic_response.get("bairro", ""),
            "cidade" : dic_response.get("localidade", ""),
            "estado" : dic_response.get("estado", ""),
        }

        

    return render(request, "cep/index.html", {"dados": dados})
