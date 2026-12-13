import re

class OrderReader:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_file(self):
        with open(self.file_path, encoding="utf-8") as file:
            lines = file.readlines()
        return lines

    def parse_lines(self):
        lines = self.read_file()

        orders = []

        for line in lines:
            parts = line.strip().split(";")

            order_id, products, customer, address, phone, priority = parts

            order = Order(order_id, products, customer, address, phone, priority)

            orders.append(order)

        return orders


class Order:
    def __init__(self, order_id, products, customer, address, phone, priority):
        self.order_id = order_id
        self.products = products
        self.customer = customer
        self.address = address
        self.phone = phone
        self.priority = priority

class OrderValidator:

    def check_address(self,address):
        address_parts = address.split(". ")
        if len(address_parts) != 4:
            return False

        for part in address_parts:
         if part.strip() == "":
             return False
        return True

    def check_phone(self,phone):
        pattern = r"\+\d-\d{3}-\d{3}-\d{2}-\d{2}"
        return bool(re.fullmatch(pattern, phone))


class OrderProcessor:
    def count_products(self,products):
        dict_products={}
        for eda in products.split(","):
            dict_products[eda.strip()]=dict_products.get(eda.strip(), 0) + 1
        return dict_products

    def format_products(self,products):

        dict_products = self.count_products(products)
        s =[]
        for eda in dict_products:
            if dict_products[eda]==1:
                s.append(eda)
            else:
                s.append(eda+" "+ f'x{dict_products[eda]}')
        return ', '.join(s)

    def format_address(self,address):
        parts = address.split(". ")
        return '. '.join(parts[1:])

    def sort_orders(self, orders):
        s = sorted(orders, key=self.get_sort_key)
        return s

    def get_sort_key(self, order):
        priority_order = {
            'MAX': 0,
            'MIDDLE': 1,
            'LOW': 2
        }
        country = order.address.split(". ")[0]
        if country == "Россия":
            country_order = 0
        else:
            country_order = 1
        priority = priority_order[order.priority]
        return (country_order, country,priority)

    def filter_orders(self,orders):
        correct_orders=[]
        uncorrect_orders=[]
        validator = OrderValidator()
        for order in orders:
            if validator.check_address(order.address) and validator.check_phone(order.phone):
                correct_orders.append(order)
            else:
                uncorrect_orders.append(order)
        return correct_orders, uncorrect_orders


class OrderWriter:
    def write_invalid_orders(self, uncorrect_orders):
        validator = OrderValidator()
        s = ''

        for order in uncorrect_orders:

            if not validator.check_phone(order.phone):
                type_mistake=2
                if order.phone.strip() == "":
                    s = s + order.order_id + ';' + str(type_mistake) + ';' + 'no data' + '\n'
                else:
                    s = s + order.order_id + ';' + str(type_mistake) + ';' + order.phone + '\n'
            if not validator.check_address(order.address):
                type_mistake = 1
                if order.address.strip() == "":
                    s = s + order.order_id + ';' + str(type_mistake) + ';' + 'no data' + '\n'
                else:
                    s = s + order.order_id + ';' + str(type_mistake) + ';' + order.address +'\n'
        return s

    def save_invalid_orders(self, uncorrect_orders):
        line = self.write_invalid_orders(uncorrect_orders)
        with open('non_valid_orders.txt', 'w', encoding="utf-8") as file:
            file.write(line)

    def save_valid_orders(self,correct_orders):
        processor = OrderProcessor()
        sorted_orders = processor.sort_orders(correct_orders)
        s=''
        for order in sorted_orders:
            s =s+ order.order_id + ';' + processor.format_products(order.products) + ';' + order.customer +';'+ processor.format_address(order.address)+';'+ order.phone+';'+order.priority+'\n'
        with open('order_country.txt','w',encoding="utf-8") as file:
            file.write(s)




if __name__ == "__main__":
    # 1. Читаем исходный файл
    reader = OrderReader('orders.txt')
    orders = reader.parse_lines()

    # 2. Создаём обработчик заказов
    processor = OrderProcessor()

    # 3. Разделяем заказы на корректные и некорректные
    correct_orders, uncorrect_orders = processor.filter_orders(orders)

    # 4. Создаём объект для записи результатов
    writer = OrderWriter()

    # 5. Сохраняем корректные заказы
    writer.save_valid_orders(correct_orders)

    # 6. Сохраняем некорректные заказы
    writer.save_invalid_orders(uncorrect_orders)

# validator = OrderValidator()


#
# print(validator.check_phone("+7-921-456-78-90"))
# print(validator.check_phone("+34-93-1234-567"))
# print(validator.check_phone("+4-989-234-56"))

# print(validator.check_address("Россия. Ленинградская область. Санкт-Петербург. Фонтанка"))
# print(validator.check_address("Россия. . Санкт-Петербург. Фонтанка"))
# print(validator.check_address("Россия. Санкт-Петербург. Фонтанка"))
# order = OrderReader("orders.txt")
# orders = order.parse_lines()
# print(len(orders))



        # if len(address_parts)!=4:
        #     print("Ошибка: ", order_id, address)
        #
        # for part in address_parts:
        #     if part.strip() == "":
        #         print("Пустая часть адреса:", order_id)