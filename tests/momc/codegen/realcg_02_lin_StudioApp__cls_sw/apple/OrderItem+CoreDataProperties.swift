//
//  OrderItem+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias OrderItemCoreDataPropertiesSet = NSSet

extension OrderItem {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<OrderItem> {
        return NSFetchRequest<OrderItem>(entityName: "OrderItem")
    }

    @NSManaged public var addedToCart: Bool
    @NSManaged public var createdAt: Date?
    @NSManaged public var currency: String?
    @NSManaged public var identifier: String?
    @NSManaged public var imageUrl: String?
    @NSManaged public var name: String?
    @NSManaged public var price: Int32
    @NSManaged public var quantity: Int32
    @NSManaged public var type: String?
    @NSManaged public var order: Order?
    @NSManaged public var orderItemProducts: NSOrderedSet?

}

// MARK: Generated accessors for orderItemProducts
extension OrderItem {

    @objc(insertObject:inOrderItemProductsAtIndex:)
    @NSManaged public func insertIntoOrderItemProducts(_ value: OrderItemProduct, at idx: Int)

    @objc(removeObjectFromOrderItemProductsAtIndex:)
    @NSManaged public func removeFromOrderItemProducts(at idx: Int)

    @objc(insertOrderItemProducts:atIndexes:)
    @NSManaged public func insertIntoOrderItemProducts(_ values: [OrderItemProduct], at indexes: NSIndexSet)

    @objc(removeOrderItemProductsAtIndexes:)
    @NSManaged public func removeFromOrderItemProducts(at indexes: NSIndexSet)

    @objc(replaceObjectInOrderItemProductsAtIndex:withObject:)
    @NSManaged public func replaceOrderItemProducts(at idx: Int, with value: OrderItemProduct)

    @objc(replaceOrderItemProductsAtIndexes:withOrderItemProducts:)
    @NSManaged public func replaceOrderItemProducts(at indexes: NSIndexSet, with values: [OrderItemProduct])

    @objc(addOrderItemProductsObject:)
    @NSManaged public func addToOrderItemProducts(_ value: OrderItemProduct)

    @objc(removeOrderItemProductsObject:)
    @NSManaged public func removeFromOrderItemProducts(_ value: OrderItemProduct)

    @objc(addOrderItemProducts:)
    @NSManaged public func addToOrderItemProducts(_ values: NSOrderedSet)

    @objc(removeOrderItemProducts:)
    @NSManaged public func removeFromOrderItemProducts(_ values: NSOrderedSet)

}

extension OrderItem : Identifiable {

}
