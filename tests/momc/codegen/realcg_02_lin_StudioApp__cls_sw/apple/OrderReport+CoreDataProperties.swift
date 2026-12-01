//
//  OrderReport+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias OrderReportCoreDataPropertiesSet = NSSet

extension OrderReport {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<OrderReport> {
        return NSFetchRequest<OrderReport>(entityName: "OrderReport")
    }

    @NSManaged public var grossAmount: Int32
    @NSManaged public var studioTotals: Int32
    @NSManaged public var type: String?

}
