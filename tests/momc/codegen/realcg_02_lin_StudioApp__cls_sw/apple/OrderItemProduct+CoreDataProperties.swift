//
//  OrderItemProduct+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias OrderItemProductCoreDataPropertiesSet = NSSet

extension OrderItemProduct {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<OrderItemProduct> {
        return NSFetchRequest<OrderItemProduct>(entityName: "OrderItemProduct")
    }

    @NSManaged public var contentHash: Int64
    @NSManaged public var fullName: String?
    @NSManaged public var identifier: String?
    @NSManaged public var isAdaptiveCrop: Bool
    @NSManaged public var layoutId: String?
    @NSManaged public var previewThumbnail: Data?
    @NSManaged public var cartItem: OrderItem?
    @NSManaged public var nodeList: NSOrderedSet?
    @NSManaged public var photo: GalleryItem?
    @NSManaged public var product: PriceSheetItemProduct?

}

// MARK: Generated accessors for nodeList
extension OrderItemProduct {

    @objc(insertObject:inNodeListAtIndex:)
    @NSManaged public func insertIntoNodeList(_ value: ProductNode, at idx: Int)

    @objc(removeObjectFromNodeListAtIndex:)
    @NSManaged public func removeFromNodeList(at idx: Int)

    @objc(insertNodeList:atIndexes:)
    @NSManaged public func insertIntoNodeList(_ values: [ProductNode], at indexes: NSIndexSet)

    @objc(removeNodeListAtIndexes:)
    @NSManaged public func removeFromNodeList(at indexes: NSIndexSet)

    @objc(replaceObjectInNodeListAtIndex:withObject:)
    @NSManaged public func replaceNodeList(at idx: Int, with value: ProductNode)

    @objc(replaceNodeListAtIndexes:withNodeList:)
    @NSManaged public func replaceNodeList(at indexes: NSIndexSet, with values: [ProductNode])

    @objc(addNodeListObject:)
    @NSManaged public func addToNodeList(_ value: ProductNode)

    @objc(removeNodeListObject:)
    @NSManaged public func removeFromNodeList(_ value: ProductNode)

    @objc(addNodeList:)
    @NSManaged public func addToNodeList(_ values: NSOrderedSet)

    @objc(removeNodeList:)
    @NSManaged public func removeFromNodeList(_ values: NSOrderedSet)

}

extension OrderItemProduct : Identifiable {

}
