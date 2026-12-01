//
//  PriceSheetItemPurchasable+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias PriceSheetItemPurchasableCoreDataPropertiesSet = NSSet

extension PriceSheetItemPurchasable {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<PriceSheetItemPurchasable> {
        return NSFetchRequest<PriceSheetItemPurchasable>(entityName: "PriceSheetItemPurchasable")
    }

    @NSManaged public var desc: String?
    @NSManaged public var fullName: String?
    @NSManaged public var identifier: String?
    @NSManaged public var livePreview: Bool
    @NSManaged public var name: String?
    @NSManaged public var quantity: Int32
    @NSManaged public var product: PriceSheetItemProduct?
    @NSManaged public var psi: PriceSheetItem?

}

extension PriceSheetItemPurchasable : Identifiable {

}
