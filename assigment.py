# Classes

class DeliveryAddress:
    def __init__(self, city, street, buildingNumber):
        self.city = city
        self.street = street
        self.buildingNumber = buildingNumber

    def GetFullAddress(self):
        return str(self.buildingNumber) + " " + self.street + ", " + self.city


class Shipment:
    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        if not trackingCode.strip():
            raise ValueError("Tracking code cannot be empty.")

        self.__trackingCode = trackingCode
        self.Description = description
        self.Weight = weight
        self.DeliveryFee = deliveryFee
        self.Destination = destination

    @property
    def TrackingCode(self):
        return self.__trackingCode

    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if isinstance(value, str) and value.strip():
            self.__description = value
        else:
            raise ValueError("Description cannot be empty.")

    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0:
            self.__weight = value
        else:
            raise ValueError("Weight must be greater than zero.")

    @property
    def DeliveryFee(self):
        return self.__deliveryFee

    @DeliveryFee.setter
    def DeliveryFee(self, value):
        if isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0:
            self.__deliveryFee = value
        else:
            raise ValueError("Delivery fee must be greater than zero.")

    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        if isinstance(value, DeliveryAddress):
            self.__destination = value
        else:
            raise ValueError("Invalid destination.")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if isinstance(newFee, (int, float)) and not isinstance(newFee, bool) and newFee > 0:
            self.__deliveryFee = newFee
            return True
        return False

    def PrintShipment(self):
        print("Tracking Code:", self.TrackingCode)
        print("Description:", self.Description)
        print("Weight:", self.Weight, "KG")
        print("Delivery Fee:", self.DeliveryFee, "EGP")
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class StandardShipment(Shipment):
    def PrintShipment(self):
        print("\nStandard Shipment")
        super().PrintShipment()


class ExpressShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination, extraFee):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)
        self.ExtraFee = extraFee

    @property
    def ExtraFee(self):
        return self.__extraFee

    @ExtraFee.setter
    def ExtraFee(self, value):
        if isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0:
            self.__extraFee = value
        else:
            raise ValueError("Extra fee cannot be negative.")

    @property
    def EstimatedCost(self):
        return super().EstimatedCost + self.ExtraFee

    def PrintShipment(self):
        print("\nExpress Shipment")
        super().PrintShipment()
        print("Extra Fee:", self.ExtraFee, "EGP")
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class InternationalShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee,
                 destination, destinationCountry, customsFee):

        super().__init__(trackingCode, description, weight, deliveryFee, destination)
        self.DestinationCountry = destinationCountry
        self.CustomsFee = customsFee

    @property
    def DestinationCountry(self):
        return self.__destinationCountry

    @DestinationCountry.setter
    def DestinationCountry(self, value):
        if isinstance(value, str) and value.strip():
            self.__destinationCountry = value
        else:
            raise ValueError("Destination country cannot be empty.")

    @property
    def CustomsFee(self):
        return self.__customsFee

    @CustomsFee.setter
    def CustomsFee(self, value):
        if isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0:
            self.__customsFee = value
        else:
            raise ValueError("Customs fee cannot be negative.")

    @property
    def EstimatedCost(self):
        return super().EstimatedCost + self.CustomsFee

    def PrintShipment(self):
        print("\nInternational Shipment")
        super().PrintShipment()
        print("Destination Country:", self.DestinationCountry)
        print("Customs Fee:", self.CustomsFee, "EGP")
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class DeliveryCenter:
    def __init__(self, centerName):
        if not centerName.strip():
            raise ValueError("Center name cannot be empty.")

        self.__centerName = centerName
        self.__shipments = [None] * 20

    @property
    def CenterName(self):
        return self.__centerName

    @property
    def Shipments(self):
        return [item for item in self.__shipments if item is not None]

    def __getitem__(self, index):
        if isinstance(index, int) and not isinstance(index, bool) and 0 <= index < 20:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if isinstance(index, int) and not isinstance(index, bool) and 0 <= index < 20:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def RemoveShipment(self, trackingCode):
        for i in range(20):
            if self.__shipments[i] is not None:
                if self.__shipments[i].TrackingCode == trackingCode:
                    self.__shipments[i] = None
                    return True
        return False

    def PrintAllShipments(self):
        print("\n================================")
        print("Delivery Center:", self.CenterName)
        print("================================")

        for shipment in self.__shipments:
            if shipment is not None:
                shipment.PrintShipment()
                print("--------------------------------")


# Main Program

def read_text(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_positive_number(message):
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Value must be greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


def read_nonnegative_number(message):
    while True:
        try:
            value = float(input(message))
            if value >= 0:
                return value
            print("Value cannot be negative.")
        except ValueError:
            print("Please enter a valid number.")


def read_shipment_data():
    trackingCode = read_text("Tracking Code: ")
    description = read_text("Description: ")

    weight = read_positive_number("Weight: ")
    deliveryFee = read_positive_number("Delivery Fee: ")

    city = read_text("City: ")
    street = read_text("Street: ")
    buildingNumber = int(read_positive_number("Building Number: "))

    address = DeliveryAddress(city, street, buildingNumber)

    return trackingCode, description, weight, deliveryFee, address


def main():

    centerName = read_text("Enter Delivery Center Name: ")
    center = DeliveryCenter(centerName)

    # Standard Shipment
    print("\nEnter Standard Shipment Data")

    code, desc, weight, fee, address = read_shipment_data()

    standard = StandardShipment(code, desc, weight, fee, address)
    center.AddShipment(standard)
    print("Shipment Added Successfully.")

    # Express Shipment
    print("\nEnter Express Shipment Data")

    code, desc, weight, fee, address = read_shipment_data()
    extraFee = read_nonnegative_number("Extra Fee: ")

    express = ExpressShipment(code, desc, weight, fee, address, extraFee)
    center.AddShipment(express)
    print("Shipment Added Successfully.")

    # International Shipment
    print("\nEnter International Shipment Data")

    code, desc, weight, fee, address = read_shipment_data()
    country = read_text("Destination Country: ")
    customsFee = read_nonnegative_number("Customs Fee: ")

    international = InternationalShipment(
        code, desc, weight, fee, address, country, customsFee
    )

    center.AddShipment(international)
    print("Shipment Added Successfully.")

    # Print All Shipments
    center.PrintAllShipments()

    # Search for a Shipment
    searchCode = read_text("\nEnter Tracking Code to search: ")
    found = False

    for shipment in center.Shipments:
        if shipment.TrackingCode == searchCode:
            print("\nShipment Found:")
            shipment.PrintShipment()
            found = True
            break

    if not found:
        print("Shipment not found.")

    # Remove a Shipment
    removeCode = read_text("\nEnter Tracking Code to remove: ")

    if center.RemoveShipment(removeCode):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment not found.")

    # Print Remaining Shipments
    print("\nRemaining Shipments:")
    center.PrintAllShipments()
main()
