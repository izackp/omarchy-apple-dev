//
//  ItemCategory+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias ItemCategoryCoreDataPropertiesSet = NSSet

extension ItemCategory {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<ItemCategory> {
        return NSFetchRequest<ItemCategory>(entityName: "ItemCategory")
    }

    @NSManaged public var displayPriority: Int32
    @NSManaged public var identifier: String?
    @NSManaged public var key: String?
    @NSManaged public var name: String?
    @NSManaged public var thumbnail: String?
    @NSManaged public var associatedPSIList: NSSet?

}

// MARK: Generated accessors for associatedPSIList
extension ItemCategory {

    @objc(addAssociatedPSIListObject:)
    @NSManaged public func addToAssociatedPSIList(_ value: PriceSheetItemProduct)

    @objc(removeAssociatedPSIListObject:)
    @NSManaged public func removeFromAssociatedPSIList(_ value: PriceSheetItemProduct)

    @objc(addAssociatedPSIList:)
    @NSManaged public func addToAssociatedPSIList(_ values: NSSet)

    @objc(removeAssociatedPSIList:)
    @NSManaged public func removeFromAssociatedPSIList(_ values: NSSet)

}

extension ItemCategory : Identifiable {

}
