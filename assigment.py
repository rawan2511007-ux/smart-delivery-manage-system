## Classes

import copy


class DeliveryAddress:
    def __init__(self, city, street, buildingNumber):
        self.city = city
        self.street = street
        self.buildingNumber = buildingNumber

    def GetFullAddress(self):
        return str(self.buildingNumber) + " " + self.street + ", " + self.city


class Shipment:
    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        self.__trackingCode = trackingCode
        self.__description = description
        self.__weight = weight
        self.__deliveryFee = deliveryFee
        self.Destination = destination

    @property
    def TrackingCode(self):
        return self.__trackingCode

    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if isinstance(value, str) and value.strip() != "":
            self.__description = value
        else:
            print("Invalid description.")

    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if isinstance(value, (int, float)) and value > 0:
            self.__weight = value
        else:
            print("Invalid weight.")

    @property
    def DeliveryFee(self):
        return self.__deliveryFee

    @property
    def EstimatedCost(self):
        return self.__deliveryFee + (self.__weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.__deliveryFee = newFee
            print("Delivery fee updated successfully.")
        else:
            print("Invalid delivery fee.")

    def PrintShipment(self):
        print("---Tracking Code:")
        print(self.TrackingCode)
        print("Description:")
        print(self.Description)
        print("Weight:", self.Weight, "KG")
        print("Delivery Fee:", self.DeliveryFee, "EGP")
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def __getitem__(self, index):
        if 0 <= index < 10:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 10:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


# Main Program

def main():
    center = DeliveryCenter()

    # Enter three shipments
    for i in range(3):
        print("\nEnter Shipment", i + 1, "Data")

        trackingCode = input("Tracking Code: ")
        description = input("Description: ")

        while True:
            try:
                weight = float(input("Weight: "))
                if weight > 0:
                    break
                print("Weight must be greater than 0.")
            except ValueError:
                print("Please enter a valid number.")

        while True:
            try:
                deliveryFee = float(input("Delivery Fee: "))
                if deliveryFee > 0:
                    break
                print("Delivery fee must be greater than 0.")
            except ValueError:
                print("Please enter a valid number.")

        city = input("City: ")
        street = input("Street: ")

        while True:
            try:
                buildingNumber = int(input("Building Number: "))
                break
            except ValueError:
                print("Please enter a valid building number.")

        address = DeliveryAddress(city, street, buildingNumber)

        shipment = Shipment(
            trackingCode,
            description,
            weight,
            deliveryFee,
            address
        )

        if center.AddShipment(shipment):
            print("\nShipment added successfully.")
        else:
            print("\nDelivery Center is full.")

    # Display all shipments
    print("\n--- All Shipments ---")

    for i in range(3):
        shipment = center[i]
        if shipment is not None:
            shipment.PrintShipment()
            print()

    # Search for a shipment
    searchCode = input("Enter a tracking code to search: ")

    found = False

    for i in range(10):
        shipment = center[i]

        if shipment is not None and shipment.TrackingCode == searchCode:
            print("\nShipment found:", shipment.TrackingCode, "-", shipment.Description)
            found = True
            break

    if not found:
        print("Shipment not found.")

    # Copy address demonstration
    print("\n--- Delivery Address Copy Demonstration ---")

    originalAddress = DeliveryAddress("Cairo", "Tahrir Street", 15)
    copiedAddress = copy.copy(originalAddress)

    copiedAddress.city = "Alexandria"
    copiedAddress.street = "Corniche Street"
    copiedAddress.buildingNumber = 20

    print("Original Address:", originalAddress.GetFullAddress())
    print("Copied Address:", copiedAddress.GetFullAddress())


main()