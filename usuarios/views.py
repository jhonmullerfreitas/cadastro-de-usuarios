from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Usuario
from datetime import datetime
from django.forms.models import model_to_dict

class UsuarioView(APIView):
    def post(self, request):
        try:
            usuario = Usuario.objects.create(
                **request.data,
                criado_em = datetime.now(),
                atualizado_em = datetime.now()
            )

            return Response(model_to_dict(usuario), 201)
        except:
            return Response({'msg': 'A requisição falhou'}, 401)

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

    def patch(self, request, id=None):
        try:
            usuario = Usuario.objects.get(id=id)
            items = request.data.items()
            
            for campo, valor in items:
                setattr(usuario, campo, valor)

            print('até aqui')
            setattr(usuario, 'atualizado_em', datetime.now())

            usuario.save()

            return Response({'msg': 'Usuário atualizado com sucesso!'}, 200)
        except Usuario.DoesNotExist:
            return Response({'msg': 'Usuário não encontrado!'})
    

    def delete(self, request, email=None, id=None):
        try:
            if id is not None:
                usuario = Usuario.objects.filter(id=id).first()
                usuario.delete()
                
                return Response({'msg':'Usuário deletado com sucesso!'}, 204)
            elif email is not None:
                usuario = Usuario.objects.filter(email=email).first()
                usuario.delete()

                return Response({'msg':'Usuário deletado com sucesso!'}, 204)
            else:
                return Response({'msg':'Erro!'}, 400)
            
        except:
            return Response({'msg':'Usuário não encontrado'}, 404)