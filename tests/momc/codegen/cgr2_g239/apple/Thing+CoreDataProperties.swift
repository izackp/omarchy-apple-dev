//
//  Thing+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import Mm

public typealias ThingCoreDataPropertiesSet = NSSet

extension Thing {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Thing> {
        return NSFetchRequest<Thing>(entityName: "Thing")
    }

    @NSManaged public var parent5: Thing?
    @NSManaged public var value2: NSSet?

}

// MARK: Generated accessors for value2
extension Thing {

    @objc(addValue2Object:)
    @NSManaged public func addToValue2(_ value: Thing)

    @objc(removeValue2Object:)
    @NSManaged public func removeFromValue2(_ value: Thing)

    @objc(addValue2:)
    @NSManaged public func addToValue2(_ values: NSSet)

    @objc(removeValue2:)
    @NSManaged public func removeFromValue2(_ values: NSSet)

}

extension Thing : Identifiable {

}
