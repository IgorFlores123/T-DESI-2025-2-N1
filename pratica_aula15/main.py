from models.cliente import Cliente
from dao.cliente_dao import ClienteDAO

dao = ClienteDAO()
dao.listar_todos()

cliente_01 = Cliente(1, "Igor", "igorfloresbr@gmail.com")
