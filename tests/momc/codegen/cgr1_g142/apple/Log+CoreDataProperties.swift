//
//  Log+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias LogCoreDataPropertiesSet = NSSet

extension Log {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Log> {
        return NSFetchRequest<Log>(entityName: "Log")
    }

    @NSManaged public var class_: Shop?
    @NSManaged public var value2: NSOrderedSet?

}

// MARK: Generated accessors for value2
extension Log {

    @objc(insertObject:inValue2AtIndex:)
    @NSManaged public func insertIntoValue2(_ value: Y2, at idx: Int)

    @objc(removeObjectFromValue2AtIndex:)
    @NSManaged public func removeFromValue2(at idx: Int)

    @objc(insertValue2:atIndexes:)
    @NSManaged public func insertIntoValue2(_ values: [Y2], at indexes: NSIndexSet)

    @objc(removeValue2AtIndexes:)
    @NSManaged public func removeFromValue2(at indexes: NSIndexSet)

    @objc(replaceObjectInValue2AtIndex:withObject:)
    @NSManaged public func replaceValue2(at idx: Int, with value: Y2)

    @objc(replaceValue2AtIndexes:withValue2:)
    @NSManaged public func replaceValue2(at indexes: NSIndexSet, with values: [Y2])

    @objc(addValue2Object:)
    @NSManaged public func addToValue2(_ value: Y2)

    @objc(removeValue2Object:)
    @NSManaged public func removeFromValue2(_ value: Y2)

    @objc(addValue2:)
    @NSManaged public func addToValue2(_ values: NSOrderedSet)

    @objc(removeValue2:)
    @NSManaged public func removeFromValue2(_ values: NSOrderedSet)

}
