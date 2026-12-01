//
//  C+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import Foo

public typealias CCoreDataPropertiesSet = NSSet

extension C {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<C> {
        return NSFetchRequest<C>(entityName: "C")
    }

    @NSManaged public var t: Bar?
    @NSManaged public var r: D?
    @NSManaged public var m: NSSet?
    @NSManaged public var s: C?

}

// MARK: Generated accessors for m
extension C {

    @objc(addMObject:)
    @NSManaged public func addToM(_ value: D)

    @objc(removeMObject:)
    @NSManaged public func removeFromM(_ value: D)

    @objc(addM:)
    @NSManaged public func addToM(_ values: NSSet)

    @objc(removeM:)
    @NSManaged public func removeFromM(_ values: NSSet)

}

extension C : Identifiable {

}
