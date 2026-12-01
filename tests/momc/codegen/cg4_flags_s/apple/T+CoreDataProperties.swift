//
//  T+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias TCoreDataPropertiesSet = NSSet

extension T {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<T> {
        return NSFetchRequest<T>(entityName: "T")
    }

    @NSManaged public var b1: Data?
    @NSManaged public var s1: String?
    @NSManaged public var t1: String?
    @NSManaged public var d1: Int32
    @NSManaged public var d2: String?
    @NSManaged public var z1: Int16
    @NSManaged public var o2: Date?

}

extension T : Identifiable {

}
