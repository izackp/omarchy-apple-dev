//
//  Y2+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import Mm

public typealias Y2CoreDataPropertiesSet = NSSet

extension Y2 {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Y2> {
        return NSFetchRequest<Y2>(entityName: "Y2")
    }

    @NSManaged public var class_: X1?

}
