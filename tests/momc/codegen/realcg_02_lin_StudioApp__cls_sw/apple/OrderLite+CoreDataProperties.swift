//
//  OrderLite+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias OrderLiteCoreDataPropertiesSet = NSSet

extension OrderLite {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<OrderLite> {
        return NSFetchRequest<OrderLite>(entityName: "OrderLite")
    }

    @NSManaged public var credit: Int32
    @NSManaged public var total: Int32
    @NSManaged public var totalWithCredit: Int32

}
