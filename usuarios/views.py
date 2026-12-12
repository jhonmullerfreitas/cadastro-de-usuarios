from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Usuario
from datetime import datetime
from django.forms.models import model_to_dict

class UsuarioView(APIView):
    def post(self, request):

        usuario_data = request.data

        usuario = Usuario.objects.create(
            nome = usuario_data['nome'],
            cpf = usuario_data['cpf'],
            email = usuario_data['email'],
            nascimento = usuario_data['nascimento'],
            criado_em = datetime.now(),
            atualizado_em = datetime.now()
        )

        return Response(model_to_dict(usuario), 201)

    def get(self, request, email=None):

        if email is not None:
            try:
                usuario = Usuario.objects.get(email=email)
                return Response(model_to_dict(usuario))
            except:
                return Response({'msg': 'Usuário não encontrado'}, 404)

        usuarios = Usuario.objects.all()
        usuario_dict = []

        for usuario in usuarios:
            usuario_dict.append(model_to_dict(usuario))

        return Response(usuario_dict)

    

    def delete(self, request, email=None):
        try:
            usuario = Usuario.objects.get(email=email)
            usuario.delete()

            return Response({'msg':'Usuário deletado com sucesso!'}, 204)
        except:
            return Response({'msg':'Usuário não encontrado'}, 404)