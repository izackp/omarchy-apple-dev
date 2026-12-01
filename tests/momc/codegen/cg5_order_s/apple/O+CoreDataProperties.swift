//
//  O+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias OCoreDataPropertiesSet = NSSet

extension O {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<O> {
        return NSFetchRequest<O>(entityName: "O")
    }

    @NSManaged public var z: String?
    @NSManaged public var a: String?
    @NSManaged public var m: String?
    @NSManaged public var b: O?
    @NSManaged public var a2: NSSet?
    @NSManaged public var c: O?

}

// MARK: Generated accessors for a2
extension O {

    @objc(addA2Object:)
    @NSManaged public func addToA2(_ value: O)

    @objc(removeA2Object:)
    @NSManaged public func removeFromA2(_ value: O)

    @objc(addA2:)
    @NSManaged public func addToA2(_ values: NSSet)

    @objc(removeA2:)
    @NSManaged public func removeFromA2(_ values: NSSet)

}

extension O : Identifiable {

}
