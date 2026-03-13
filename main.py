class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self._size = 0  # Mantém o rastro do tamanho (O(1))

    def __len__(self):
        """Permite usar len(lista)"""
        return self._size

    def __iter__(self):
        """Permite usar 'for elemento in lista'"""
        current = self.head
        while current:
            yield current.data
            current = current.next

    def __str__(self):
        """Uma representação visual ao dar print(lista)"""
        if not self.head:
            return "Lista Vazia"
        return " -> ".join(map(str, self)) + " -> None"

    def insert_beginning(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def insert_end(self, value):
        new_node = Node(value)
        self._size += 1
        
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def search(self, value):
        """Usa a facilidade do iterador"""
        return value in self

    def remove(self, value):
        current = self.head
        previous = None

        while current:
            if current.data == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                
                self._size -= 1
                return True
            
            previous = current
            current = current.next
        return False

lista = LinkedList()

# Inserindo dados
for v in [3, 2, 1]:
    lista.insert_beginning(v)

print(f"Lista atual: {lista}")
print(f"Quantos itens? {len(lista)}")

# Verificação simples
alvo = 2
if alvo in lista:
    print(f"O {alvo} ta na lista!")

lista.remove(2)
print(f"Apos remover o {alvo}: {lista}")