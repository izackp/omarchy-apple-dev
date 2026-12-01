//
//  Baz+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias BazCoreDataPropertiesSet = NSSet

extension Baz {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Baz> {
        return NSFetchRequest<Baz>(entityName: "Baz")
    }

    @NSManaged public var b: NSManagedObject?
    @NSManaged public var c: NSSet?

}

// MARK: Generated accessors for c
extension Baz {

    @objc(addCObject:)
    @NSManaged public func addToC(_ value: Baz)

    @objc(removeCObject:)
    @NSManaged public func removeFromC(_ value: Baz)

    @objc(addC:)
    @NSManaged public func addToC(_ values: NSSet)

    @objc(removeC:)
    @NSManaged public func removeFromC(_ values: NSSet)

}

extension Baz : Identifiable {

}
