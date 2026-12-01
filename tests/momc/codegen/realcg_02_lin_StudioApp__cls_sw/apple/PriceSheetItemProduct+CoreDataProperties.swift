//
//  PriceSheetItemProduct+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias PriceSheetItemProductCoreDataPropertiesSet = NSSet

extension PriceSheetItemProduct {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<PriceSheetItemProduct> {
        return NSFetchRequest<PriceSheetItemProduct>(entityName: "PriceSheetItemProduct")
    }

    @NSManaged public var bulkMultiplier: Int32
    @NSManaged public var createdAt: Date?
    @NSManaged public var displayPriority: Int32
    @NSManaged public var fullName: String?
    @NSManaged public var identifier: String?
    @NSManaged public var imageUrl: String?
    @NSManaged public var isDigitalDownload: Bool
    @NSManaged public var livePreview: Bool
    @NSManaged public var name: String?
    @NSManaged public var popularRate: Int32
    @NSManaged public var price: Int32
    @NSManaged public var themeable: Bool
    @NSManaged public var updatedAt: Date?
    @NSManaged public var category: ItemCategory?
    @NSManaged public var orderItemProductList: NSSet?
    @NSManaged public var pispList: NSSet?

}

// MARK: Generated accessors for orderItemProductList
extension PriceSheetItemProduct {

    @objc(addOrderItemProductListObject:)
    @NSManaged public func addToOrderItemProductList(_ value: OrderItemProduct)

    @objc(removeOrderItemProductListObject:)
    @NSManaged public func removeFromOrderItemProductList(_ value: OrderItemProduct)

    @objc(addOrderItemProductList:)
    @NSManaged public func addToOrderItemProductList(_ values: NSSet)

    @objc(removeOrderItemProductList:)
    @NSManaged public func removeFromOrderItemProductList(_ values: NSSet)

}

// MARK: Generated accessors for pispList
extension PriceSheetItemProduct {

    @objc(addPispListObject:)
    @NSManaged public func addToPispList(_ value: PriceSheetItemPurchasable)

    @objc(removePispListObject:)
    @NSManaged public func removeFromPispList(_ value: PriceSheetItemPurchasable)

    @objc(addPispList:)
    @NSManaged public func addToPispList(_ values: NSSet)

    @objc(removePispList:)
    @NSManaged public func removeFromPispList(_ values: NSSet)

}

extension PriceSheetItemProduct : Identifiable {

}
