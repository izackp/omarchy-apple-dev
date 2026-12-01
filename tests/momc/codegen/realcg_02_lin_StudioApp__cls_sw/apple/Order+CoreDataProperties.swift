//
//  Order+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias OrderCoreDataPropertiesSet = NSSet

extension Order {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Order> {
        return NSFetchRequest<Order>(entityName: "Order")
    }

    @NSManaged public var basicRetouchCount: Int32
    @NSManaged public var basicRetouchTotal: Int32
    @NSManaged public var discount: Int32
    @NSManaged public var giftCardDiscount: Int32
    @NSManaged public var labName: String?
    @NSManaged public var offerDiscount: Int32
    @NSManaged public var shipping: Int32
    @NSManaged public var subtotal: Int32
    @NSManaged public var taxes: Int32
    @NSManaged public var orderItemList: NSOrderedSet?

}

// MARK: Generated accessors for orderItemList
extension Order {

    @objc(insertObject:inOrderItemListAtIndex:)
    @NSManaged public func insertIntoOrderItemList(_ value: OrderItem, at idx: Int)

    @objc(removeObjectFromOrderItemListAtIndex:)
    @NSManaged public func removeFromOrderItemList(at idx: Int)

    @objc(insertOrderItemList:atIndexes:)
    @NSManaged public func insertIntoOrderItemList(_ values: [OrderItem], at indexes: NSIndexSet)

    @objc(removeOrderItemListAtIndexes:)
    @NSManaged public func removeFromOrderItemList(at indexes: NSIndexSet)

    @objc(replaceObjectInOrderItemListAtIndex:withObject:)
    @NSManaged public func replaceOrderItemList(at idx: Int, with value: OrderItem)

    @objc(replaceOrderItemListAtIndexes:withOrderItemList:)
    @NSManaged public func replaceOrderItemList(at indexes: NSIndexSet, with values: [OrderItem])

    @objc(addOrderItemListObject:)
    @NSManaged public func addToOrderItemList(_ value: OrderItem)

    @objc(removeOrderItemListObject:)
    @NSManaged public func removeFromOrderItemList(_ value: OrderItem)

    @objc(addOrderItemList:)
    @NSManaged public func addToOrderItemList(_ values: NSOrderedSet)

    @objc(removeOrderItemList:)
    @NSManaged public func removeFromOrderItemList(_ values: NSOrderedSet)

}
