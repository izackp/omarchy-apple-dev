//
//  OrderBase+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias OrderBaseCoreDataPropertiesSet = NSSet

extension OrderBase {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<OrderBase> {
        return NSFetchRequest<OrderBase>(entityName: "OrderBase")
    }

    @NSManaged public var cachedBackgroundUrl: String?
    @NSManaged public var cachedPhotoUrl: String?
    @NSManaged public var customerName: String?
    @NSManaged public var identifier: String?
    @NSManaged public var jobName: String?
    @NSManaged public var num: String?
    @NSManaged public var status: String?
    @NSManaged public var storedAt: Date?
    @NSManaged public var submittedAt: Date?

}

extension OrderBase : Identifiable {

}
