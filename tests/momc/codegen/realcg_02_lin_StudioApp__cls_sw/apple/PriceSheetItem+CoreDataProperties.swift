//
//  PriceSheetItem+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias PriceSheetItemCoreDataPropertiesSet = NSSet

extension PriceSheetItem {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<PriceSheetItem> {
        return NSFetchRequest<PriceSheetItem>(entityName: "PriceSheetItem")
    }

    @NSManaged public var createdAt: Date?
    @NSManaged public var deletedAt: Date?
    @NSManaged public var desc: String?
    @NSManaged public var displayPriority: Int32
    @NSManaged public var featuredAt: Date?
    @NSManaged public var fullName: String?
    @NSManaged public var hasDigitalDownloads: Bool
    @NSManaged public var identifier: String?
    @NSManaged public var imageUrl: String?
    @NSManaged public var name: String?
    @NSManaged public var price: Int32
    @NSManaged public var type: String?
    @NSManaged public var updatedAt: Date?
    @NSManaged public var parent: NSOrderedSet?
    @NSManaged public var purchasableList: NSOrderedSet?
    @NSManaged public var subProducts: NSOrderedSet?

}

// MARK: Generated accessors for parent
extension PriceSheetItem {

    @objc(insertObject:inParentAtIndex:)
    @NSManaged public func insertIntoParent(_ value: PriceSheetItem, at idx: Int)

    @objc(removeObjectFromParentAtIndex:)
    @NSManaged public func removeFromParent(at idx: Int)

    @objc(insertParent:atIndexes:)
    @NSManaged public func insertIntoParent(_ values: [PriceSheetItem], at indexes: NSIndexSet)

    @objc(removeParentAtIndexes:)
    @NSManaged public func removeFromParent(at indexes: NSIndexSet)

    @objc(replaceObjectInParentAtIndex:withObject:)
    @NSManaged public func replaceParent(at idx: Int, with value: PriceSheetItem)

    @objc(replaceParentAtIndexes:withParent:)
    @NSManaged public func replaceParent(at indexes: NSIndexSet, with values: [PriceSheetItem])

    @objc(addParentObject:)
    @NSManaged public func addToParent(_ value: PriceSheetItem)

    @objc(removeParentObject:)
    @NSManaged public func removeFromParent(_ value: PriceSheetItem)

    @objc(addParent:)
    @NSManaged public func addToParent(_ values: NSOrderedSet)

    @objc(removeParent:)
    @NSManaged public func removeFromParent(_ values: NSOrderedSet)

}

// MARK: Generated accessors for purchasableList
extension PriceSheetItem {

    @objc(insertObject:inPurchasableListAtIndex:)
    @NSManaged public func insertIntoPurchasableList(_ value: PriceSheetItemPurchasable, at idx: Int)

    @objc(removeObjectFromPurchasableListAtIndex:)
    @NSManaged public func removeFromPurchasableList(at idx: Int)

    @objc(insertPurchasableList:atIndexes:)
    @NSManaged public func insertIntoPurchasableList(_ values: [PriceSheetItemPurchasable], at indexes: NSIndexSet)

    @objc(removePurchasableListAtIndexes:)
    @NSManaged public func removeFromPurchasableList(at indexes: NSIndexSet)

    @objc(replaceObjectInPurchasableListAtIndex:withObject:)
    @NSManaged public func replacePurchasableList(at idx: Int, with value: PriceSheetItemPurchasable)

    @objc(replacePurchasableListAtIndexes:withPurchasableList:)
    @NSManaged public func replacePurchasableList(at indexes: NSIndexSet, with values: [PriceSheetItemPurchasable])

    @objc(addPurchasableListObject:)
    @NSManaged public func addToPurchasableList(_ value: PriceSheetItemPurchasable)

    @objc(removePurchasableListObject:)
    @NSManaged public func removeFromPurchasableList(_ value: PriceSheetItemPurchasable)

    @objc(addPurchasableList:)
    @NSManaged public func addToPurchasableList(_ values: NSOrderedSet)

    @objc(removePurchasableList:)
    @NSManaged public func removeFromPurchasableList(_ values: NSOrderedSet)

}

// MARK: Generated accessors for subProducts
extension PriceSheetItem {

    @objc(insertObject:inSubProductsAtIndex:)
    @NSManaged public func insertIntoSubProducts(_ value: PriceSheetItem, at idx: Int)

    @objc(removeObjectFromSubProductsAtIndex:)
    @NSManaged public func removeFromSubProducts(at idx: Int)

    @objc(insertSubProducts:atIndexes:)
    @NSManaged public func insertIntoSubProducts(_ values: [PriceSheetItem], at indexes: NSIndexSet)

    @objc(removeSubProductsAtIndexes:)
    @NSManaged public func removeFromSubProducts(at indexes: NSIndexSet)

    @objc(replaceObjectInSubProductsAtIndex:withObject:)
    @NSManaged public func replaceSubProducts(at idx: Int, with value: PriceSheetItem)

    @objc(replaceSubProductsAtIndexes:withSubProducts:)
    @NSManaged public func replaceSubProducts(at indexes: NSIndexSet, with values: [PriceSheetItem])

    @objc(addSubProductsObject:)
    @NSManaged public func addToSubProducts(_ value: PriceSheetItem)

    @objc(removeSubProductsObject:)
    @NSManaged public func removeFromSubProducts(_ value: PriceSheetItem)

    @objc(addSubProducts:)
    @NSManaged public func addToSubProducts(_ values: NSOrderedSet)

    @objc(removeSubProducts:)
    @NSManaged public func removeFromSubProducts(_ values: NSOrderedSet)

}

extension PriceSheetItem : Identifiable {

}
